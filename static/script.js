// Configuration
const BASE_URL = location.origin; // Dynamically use the current origin
const API_BASE = BASE_URL + '/api';

function showTab(tabId) {
    // Hide all contents
    document.querySelectorAll('.tab-content').forEach(el => el.classList.remove('active'));
    // Deactivate all buttons
    document.querySelectorAll('.tab-btn').forEach(el => el.classList.remove('active'));

    // Show target content
    document.getElementById(tabId).classList.add('active');
    // Activate target button
    event.target.classList.add('active');

    if (tabId === 'shared-tab') {
        loadFiles();
    }
}

function showToast(message) {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.classList.remove('hidden');
    setTimeout(() => {
        toast.classList.add('hidden');
    }, 3000);
}

// Text Handling
async function sendText() {
    const input = document.getElementById('text-input');
    const text = input.value.trim();
    if (!text) return;

    const formData = new FormData();
    formData.append('text', text);

    try {
        const res = await fetch(API_BASE + '/text', {
            method: 'POST',
            body: formData
        });
        if (res.ok) {
            input.value = '';
            showToast('Text Sent Successfully!');
        } else {
            showToast('Failed to send text.');
        }
    } catch (e) {
        showToast('Error sending text.');
        console.error(e);
    }
}

// Link Handling
async function sendLink() {
    const input = document.getElementById('link-input');
    const url = input.value.trim();
    if (!url) return;

    const formData = new FormData();
    formData.append('url', url);

    try {
        const res = await fetch(API_BASE + '/link', {
            method: 'POST',
            body: formData
        });
        if (res.ok) {
            input.value = '';
            showToast('Link Opened on Desktop!');
        } else {
            showToast('Failed to open link.');
        }
    } catch (e) {
        showToast('Error sending link.');
        console.error(e);
    }
}

// File Handling
const dropZone = document.getElementById('drop-zone');
const fileInput = document.getElementById('file-input');
const uploadBtn = document.getElementById('upload-btn');
let selectedFile = null;

dropZone.addEventListener('click', () => fileInput.click());

fileInput.addEventListener('change', (e) => handleFileSelect(e.target.files[0]));

dropZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropZone.classList.add('dragover');
});

dropZone.addEventListener('dragleave', () => dropZone.classList.remove('dragover'));

dropZone.addEventListener('drop', (e) => {
    e.preventDefault();
    dropZone.classList.remove('dragover');
    if (e.dataTransfer.files.length) {
        handleFileSelect(e.dataTransfer.files[0]);
    }
});

function handleFileSelect(file) {
    if (!file) return;
    selectedFile = file;
    document.getElementById('file-name').textContent = file.name;
    document.getElementById('drop-zone').classList.add('hidden');
    document.getElementById('file-info').classList.remove('hidden');
    document.getElementById('progress-container').classList.add('hidden');
    document.getElementById('progress-bar').style.width = '0%';
}

uploadBtn.addEventListener('click', async () => {
    if (!selectedFile) return;

    const formData = new FormData();
    formData.append('file', selectedFile);

    const xhr = new XMLHttpRequest();

    // Progress bar
    xhr.upload.addEventListener('progress', (e) => {
        if (e.lengthComputable) {
            const percent = (e.loaded / e.total) * 100;
            document.getElementById('progress-container').classList.remove('hidden');
            document.getElementById('progress-bar').style.width = percent + '%';
        }
    });

    xhr.onreadystatechange = () => {
        if (xhr.readyState === 4) {
            if (xhr.status === 200) {
                showToast('File Uploaded!');
                // Reset UI
                setTimeout(() => {
                    selectedFile = null;
                    document.getElementById('file-info').classList.add('hidden');
                    document.getElementById('drop-zone').classList.remove('hidden');
                    fileInput.value = '';
                }, 1500);
            } else {
                let errorMsg = `Upload Failed (Status ${xhr.status}).`;
                try {
                    const res = JSON.parse(xhr.responseText);
                    if (res.detail) errorMsg = `${res.detail} (Status ${xhr.status})`;
                } catch (e) {
                    console.error("Could not parse error response", e);
                }
                showToast(errorMsg);
            }
        }
    };

    xhr.open('POST', API_BASE + '/upload', true);
    xhr.send(formData);
});

// File Listing
async function loadFiles() {
    const listContainer = document.getElementById('file-list');
    listContainer.innerHTML = '<p>Loading...</p>';

    try {
        const res = await fetch(API_BASE + '/files');
        const data = await res.json();

        if (data.error) {
            listContainer.innerHTML = `<p style="color:red">Error: ${data.error}</p>`;
            return;
        }

        if (data.files.length === 0) {
            listContainer.innerHTML = '<p>No files found.</p>';
            return;
        }

        let html = '';
        data.files.forEach(file => {
            html += `<div class="file-item">
                <a href="${BASE_URL}/shared/${encodeURIComponent(file)}" target="_blank" download class="file-link">${file}</a>
            </div>`;
        });
        listContainer.innerHTML = html;
    } catch (e) {
        listContainer.innerHTML = '<p style="color:red">Failed to load files.</p>';
        console.error(e);
    }
}
