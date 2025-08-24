document.addEventListener('DOMContentLoaded', function() {
    const predColumns = [
        "BlendProperty1", "BlendProperty2", "BlendProperty3", "BlendProperty4", "BlendProperty5",
        "BlendProperty6", "BlendProperty7", "BlendProperty8", "BlendProperty9", "BlendProperty10"
    ];

    const tableContainer = document.getElementById('table-container');
    tableContainer.style.display = 'none'; 

    function loadPredictions(showTable = false) {
        fetch('/api/predictions')
            .then(response => response.json())
            .then(data => {
                const headerRow = document.getElementById('table-header');
                const body = document.getElementById('table-body');
                headerRow.innerHTML = '';
                body.innerHTML = '';
                if (data.length === 0 || !showTable) {
                    tableContainer.style.display = 'none';
                    return;
                }
                tableContainer.style.display = 'block';
                predColumns.forEach(key => {
                    const th = document.createElement('th');
                    th.textContent = key;
                    headerRow.appendChild(th);
                });
                data.forEach(row => {
                    const tr = document.createElement('tr');
                    predColumns.forEach(key => {
                        const td = document.createElement('td');
                        td.textContent = row[key];
                        tr.appendChild(td);
                    });
                    body.appendChild(tr);
                });
            });
    }

    document.getElementById('upload-form').addEventListener('submit', function(e) {
        e.preventDefault();
        const formData = new FormData(this);
        fetch('/upload', {
            method: 'POST',
            body: formData
        })
        .then(res => res.json())
        .then(data => {
            document.getElementById('upload-status').textContent = data.message;
            loadPredictions(true); 
        })
        .catch(() => {
            document.getElementById('upload-status').textContent = "Upload failed.";
        });
    });

    document.getElementById('file-upload').addEventListener('change', function() {
        const label = document.querySelector('.custom-file-upload');
        if (this.files.length > 0) {
            label.textContent = `✔ ${this.files[0].name}`;
        } else {
            label.textContent = 'Choose CSV File';
        }
    });
});