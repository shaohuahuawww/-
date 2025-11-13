// Configure PDF.js worker
pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';

// State
let pdfDoc = null;
let pageNum = 1;
let pageRendering = false;
let pageNumPending = null;
let scale = 1.5;
let currentSelectedText = '';
const API_BASE = 'http://localhost:5000/api';

// DOM Elements
const dropZone = document.getElementById('pdf-drop-zone');
const fileInput = document.getElementById('pdf-file-input');
const canvas = document.getElementById('pdf-canvas');
const ctx = canvas.getContext('2d');
const canvasContainer = document.getElementById('pdf-canvas-container');
const textLayer = document.getElementById('text-layer');
const pdfControls = document.querySelector('.pdf-controls');
const prevBtn = document.getElementById('prev-page');
const nextBtn = document.getElementById('next-page');
const pageInfo = document.getElementById('page-info');

// Translation Panel Elements
const selectedTextDisplay = document.getElementById('selected-text-display');
const translationDisplay = document.getElementById('translation-display');
const machineTranslateBtn = document.getElementById('machine-translate-btn');
const llmTranslateBtn = document.getElementById('llm-translate-btn');
const clearBtn = document.getElementById('clear-btn');

// ===== PDF Rendering =====
function renderPage(num) {
    pageRendering = true;
    pdfDoc.getPage(num).then(page => {
        const viewport = page.getViewport({ scale: scale });
        canvas.height = viewport.height;
        canvas.width = viewport.width;

        // Render PDF page to canvas
        const renderContext = {
            canvasContext: ctx,
            viewport: viewport
        };

        const renderTask = page.render(renderContext);
        renderTask.promise.then(() => {
            pageRendering = false;
            if (pageNumPending !== null) {
                renderPage(pageNumPending);
                pageNumPending = null;
            }
        });

        // Render text layer for text selection
        page.getTextContent().then(textContent => {
            // Clear previous text layer
            textLayer.innerHTML = '';
            textLayer.style.height = canvas.height + 'px';
            textLayer.style.width = canvas.width + 'px';

            // Render text layer
            pdfjsLib.renderTextLayer({
                textContent: textContent,
                container: textLayer,
                viewport: viewport,
                textDivs: []
            });
        });
    });

    pageInfo.textContent = `Page ${num} of ${pdfDoc.numPages}`;
}

function queueRenderPage(num) {
    if (pageRendering) { pageNumPending = num; } else { renderPage(num); }
}

// ===== PDF Navigation =====
function onPrevPage() {
    if (pageNum <= 1) return;
    pageNum--;
    queueRenderPage(pageNum);
}

function onNextPage() {
    if (pageNum >= pdfDoc.numPages) return;
    pageNum++;
    queueRenderPage(pageNum);
}

function loadPDF(source) {
    pdfjsLib.getDocument(source).promise.then(pdf => {
        pdfDoc = pdf;
        pageNum = 1;

        // Hide drop zone, show canvas and controls
        dropZone.style.display = 'none';
        canvasContainer.classList.add('active');
        pdfControls.classList.add('active');

        renderPage(pageNum);
    }).catch(err => {
        alert('Error loading PDF: ' + err.message);
        console.error('Error loading PDF:', err);
    });
}

// ===== Drag and Drop =====
dropZone.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file && file.type === 'application/pdf') {
        handlePDFFile(file);
    }
});

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('drag-over');
});

dropZone.addEventListener('dragleave', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');
});

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('drag-over');

    const file = e.dataTransfer.files[0];
    if (file && file.type === 'application/pdf') {
        handlePDFFile(file);
    } else {
        alert('Please drop a PDF file');
    }
});

function handlePDFFile(file) {
    const fileReader = new FileReader();
    fileReader.onload = function() {
        const typedarray = new Uint8Array(this.result);
        loadPDF(typedarray);
    };
    fileReader.readAsArrayBuffer(file);
}

// ===== Text Selection and Translation =====
document.addEventListener('mouseup', (e) => {
    // Only detect selection within canvas container
    if (!canvasContainer.contains(e.target) && e.target !== canvas) {
        return;
    }

    const selectedText = window.getSelection().toString().trim();
    if (selectedText && selectedText.length > 0) {
        currentSelectedText = selectedText;
        selectedTextDisplay.textContent = selectedText;
        selectedTextDisplay.classList.remove('empty');
        translationDisplay.textContent = 'Click "Machine Translate" or "LLM Translate" to translate';

        // Enable translation buttons
        machineTranslateBtn.disabled = false;
        llmTranslateBtn.disabled = false;
        clearBtn.disabled = false;
    }
});

// ===== Translation Functions =====
async function translateWithMachine() {
    if (!currentSelectedText) return;

    machineTranslateBtn.disabled = true;
    translationDisplay.innerHTML = 'Translating<span class="loading"></span>';

    try {
        const response = await fetch(`${API_BASE}/translate/machine`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                text: currentSelectedText,
                source: 'en',
                target: 'zh-CN'
            })
        });

        const data = await response.json();

        if (response.ok) {
            translationDisplay.textContent = data.translation;
            translationDisplay.classList.remove('empty');
        } else {
            translationDisplay.textContent = 'Translation failed: ' + data.error;
            translationDisplay.classList.remove('empty');
        }
    } catch (error) {
        translationDisplay.textContent = 'Translation failed: ' + error.message;
        translationDisplay.classList.remove('empty');
        console.error('Machine translation error:', error);
    } finally {
        machineTranslateBtn.disabled = false;
    }
}

async function translateWithLLM() {
    if (!currentSelectedText) return;

    llmTranslateBtn.disabled = true;
    translationDisplay.textContent = '正在翻译...';
    translationDisplay.classList.remove('empty');

    try {
        const response = await fetch(`${API_BASE}/translate/llm`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                text: currentSelectedText,
                source: 'en',
                target: 'zh-CN'
            })
        });

        if (!response.ok) {
            throw new Error('翻译失败');
        }

        // Read streaming response
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        translationDisplay.textContent = ''; // Clear loading text

        while (true) {
            const {value, done} = await reader.read();
            if (done) break;

            // Decode and append chunk
            const chunk = decoder.decode(value, {stream: true});
            translationDisplay.textContent += chunk;
        }

    } catch (error) {
        translationDisplay.textContent = '❌ 翻译失败: ' + error.message + '\n\n💡 建议使用机器翻译';
        console.error('LLM translation error:', error);
    } finally {
        llmTranslateBtn.disabled = false;
    }
}

function clearTranslation() {
    currentSelectedText = '';
    selectedTextDisplay.textContent = 'No text selected';
    selectedTextDisplay.classList.add('empty');
    translationDisplay.textContent = 'Select text from the PDF to translate';
    translationDisplay.classList.add('empty');
    machineTranslateBtn.disabled = true;
    llmTranslateBtn.disabled = true;
    clearBtn.disabled = true;

    // Clear text selection
    window.getSelection().removeAllRanges();
}

// ===== Event Listeners =====
prevBtn.addEventListener('click', onPrevPage);
nextBtn.addEventListener('click', onNextPage);
machineTranslateBtn.addEventListener('click', translateWithMachine);
llmTranslateBtn.addEventListener('click', translateWithLLM);
clearBtn.addEventListener('click', clearTranslation);
