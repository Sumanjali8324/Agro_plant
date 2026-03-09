const imageInput = document.getElementById('imageInput');
const previewImage = document.getElementById('previewImage');
const placeholder = document.getElementById('placeholder');
const detectBtn = document.getElementById('detectBtn');
const loading = document.getElementById('loading');
const resultSection = document.getElementById('resultSection');

const API_URL = window.location.origin;

imageInput.addEventListener('change', function () {
    const file = this.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function (e) {
            previewImage.src = e.target.result;
            previewImage.classList.remove('hidden');
            placeholder.classList.add('hidden');
            detectBtn.disabled = false;
        }
        reader.readAsDataURL(file);
    }
});

detectBtn.addEventListener('click', async () => {
    const file = imageInput.files[0];
    const formData = new FormData();
    formData.append('file', file);

    loading.classList.remove('hidden');
    resultSection.classList.add('hidden');
    detectBtn.disabled = true;

    try {
        const response = await fetch(`${API_URL}/predict`, {
            method: 'POST',
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            document.getElementById('diseaseName').innerText = data.disease;
            document.getElementById('confidenceScore').innerText = 
                `${(data.confidence * 100).toFixed(1)}% Confidence`;
            document.getElementById('treatmentText').innerText = data.treatment;
            resultSection.classList.remove('hidden');
        } else {
            alert("Error: " + (data.detail || "Server error"));
        }
    } catch (error) {
        alert("Could not connect to server.");
    } finally {
        loading.classList.add('hidden');
        detectBtn.disabled = false;
    }
});