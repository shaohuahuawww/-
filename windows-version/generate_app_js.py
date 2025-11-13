#!/usr/bin/env python3
import os

js = open('frontend/static/app.js', 'w')
js.write("""// Configure PDF.js worker
pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';

// State
let pdfDoc = null;
let pageNum = 1;
let pageRendering = false;
let pageNumPending = null;
let scale = 1.5;
const API_BASE = 'http://localhost:5000/api';

// DOM Elements
const canvas = document.getElementById('pdf-canvas');
const ctx = canvas.getContext('2d');
const textLayer = document.getElementById('text-layer');
const pdfUpload = document.getElementById('pdf-upload');
const pdfUrl = document.getElementById('pdf-url');
const loadUrlBtn = document.getElementById('load-url');
const prevBtn = document.getElementById('prev-page');
const nextBtn = document.getElementById('next-page');
const zoomInBtn = document.getElementById('zoom-in');
const zoomOutBtn = document.getElementById('zoom-out');
const pageNumSpan = document.getElementById('page-num');
const pageCountSpan = document.getElementById('page-count');
const translationPopup = document.getElementById('translation-popup');
const overlay = document.getElementById('overlay');
const closePopupBtn = document.getElementById('close-popup');
const originalText = document.getElementById('original-text');
const machineTranslation = document.getElementById('machine-translation');
const llmTranslateBtn = document.getElementById('llm-translate-btn');
const llmTranslationResult = document.getElementById('llm-translation-result');
const llmTranslation = document.getElementById('llm-translation');

function renderPage(num) {
    pageRendering = true;
    pdfDoc.getPage(num).then(page => {
        const viewport = page.getViewport({ scale: scale });
        canvas.height = viewport.height;
        canvas.width = viewport.width;
        const renderContext = { canvasContext: ctx, viewport: viewport };
        const renderTask = page.render(renderContext);
        renderTask.promise.then(() => {
            pageRendering = false;
            if (pageNumPending !== null) {
                renderPage(pageNumPending);
                pageNumPending = null;
            }
        });
        page.getTextContent().then(textContent => {
            textLayer.innerHTML = '';
            textLayer.style.height = canvas.height + 'px';
            textLayer.style.width = canvas.width + 'px';
            pdfjsLib.renderTextLayer({
                textContent: textContent,
                container: textLayer,
                viewport: viewport,
                textDivs: []
            });
        });
    });
    pageNumSpan.textContent = num;
}

function queueRenderPage(num) {
    if (pageRendering) { pageNumPending = num; } else { renderPage(num); }
}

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

function onZoomIn() {
    scale += 0.2;
    queueRenderPage(pageNum);
}

function onZoomOut() {
    if (scale <= 0.5) return;
    scale -= 0.2;
    queueRenderPage(pageNum);
}

pdfUpload.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file && file.type === 'application/pdf') {
        const fileReader = new FileReader();
        fileReader.onload = function() {
            const typedarray = new Uint8Array(this.result);
            loadPDF(typedarray);
        };
        fileReader.readAsArrayBuffer(file);
    }
});

loadUrlBtn.addEventListener('click', () => {
    const url = pdfUrl.value.trim();
    if (url) { loadPDF(url); }
});

function loadPDF(source) {
    pdfjsLib.getDocument(source).promise.then(pdf => {
        pdfDoc = pdf;
        pageCountSpan.textContent = pdf.numPages;
        pageNum = 1;
        renderPage(pageNum);
    }).catch(err => {
        alert('Error loading PDF: ' + err.message);
        console.error('Error loading PDF:', err);
    });
}

document.addEventListener('mouseup', () => {
    const selectedText = window.getSelection().toString().trim();
    if (selectedText && selectedText.length > 0) {
        showTranslation(selectedText);
    }
});

function showTranslation(text) {
    originalText.textContent = text;
    machineTranslation.textContent = 'Translating...';
    machineTranslation.classList.add('loading');
    llmTranslationResult.classList.add('hidden');
    translationPopup.classList.remove('hidden');
    overlay.classList.remove('hidden');
    fetchMachineTranslation(text);
}

async function fetchMachineTranslation(text) {
    try {
        const response = await fetch(, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text, source: 'en', target: 'zh-CN' })
        });
        const data = await response.json();
        if (response.ok) {
            machineTranslation.textContent = data.translation;
            machineTranslation.classList.remove('loading');
        } else {
            machineTranslation.textContent = 'Translation failed: ' + data.error;
            machineTranslation.classList.remove('loading');
        }
    } catch (error) {
        machineTranslation.textContent = 'Translation failed: ' + error.message;
        machineTranslation.classList.remove('loading');
        console.error('Machine translation error:', error);
    }
}

llmTranslateBtn.addEventListener('click', async () => {
    const text = originalText.textContent;
    llmTranslationResult.classList.remove('hidden');
    llmTranslation.textContent = 'Translating with Qwen...';
    llmTranslation.classList.add('loading');
    try {
        const response = await fetch(, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text, source: 'en', target: 'zh-CN' })
        });
        const data = await response.json();
        if (response.ok) {
            llmTranslation.textContent = data.translation;
            llmTranslation.classList.remove('loading');
        } else {
            llmTranslation.textContent = 'LLM translation failed: ' + data.error;
            llmTranslation.classList.remove('loading');
        }
    } catch (error) {
        llmTranslation.textContent = 'LLM translation failed: ' + error.message;
        llmTranslation.classList.remove('loading');
        console.error('LLM translation error:', error);
    }
});

function closePopup() {
    translationPopup.classList.add('hidden');
    overlay.classList.add('hidden');
    window.getSelection().removeAllRanges();
}

closePopupBtn.addEventListener('click', closePopup);
overlay.addEventListener('click', closePopup);

document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') { closePopup(); }
});

prevBtn.addEventListener('click', onPrevPage);
nextBtn.addEventListener('click', onNextPage);
zoomInBtn.addEventListener('click', onZoomIn);
zoomOutBtn.addEventListener('click', onZoomOut);
""")
js.close()
print('app.js created successfully')
