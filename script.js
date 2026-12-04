let chromeData = {};
fetch('data.json')
    .then(response => response.json())
    .then(data => {
        chromeData = data;
        loadData('top_sites', document.querySelector('.nav-btn'));
    })
    .catch(error => {
        document.getElementById('table-body').innerHTML = `<tr><td colspan="4" style="color:#ef4444; text-align:center;">Error: data.json not found. Run the python script first!</td></tr>`;
    });

function loadData(category, btnElement) {
    document.querySelectorAll('.nav-btn').forEach(btn => btn.classList.remove('active'));
    if(btnElement) btnElement.classList.add('active');

    const thead = document.getElementById('table-head');
    const tbody = document.getElementById('table-body');
    const title = document.getElementById('page-title');
    thead.innerHTML = ''; tbody.innerHTML = '';

    if (!chromeData[category] || chromeData[category].length === 0) {
        tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; padding: 30px;">No data available for this category.</td></tr>`;
        return;
    }

    const data = chromeData[category];
    const keys = Object.keys(data[0]);

    const titles = {'top_sites': 'Most Visited Sites', 'history': 'Browsing History', 'downloads': 'Recent Downloads', 'cookies': 'Stored Cookies', 'logins': 'Saved Logins', 'autofill': 'Autofill Data', 'extensions': 'Installed Extensions'};
    title.innerText = titles[category];

    keys.forEach(key => {
        const th = document.createElement('th');
        th.innerText = key.toUpperCase().replace('_', ' ');
        thead.appendChild(th);
    });

    data.forEach(item => {
        const tr = document.createElement('tr');
        keys.forEach(key => {
            const td = document.createElement('td');
            let value = item[key];
            if (typeof value === 'boolean') value = value ? 'Yes' : 'No';
            if (key === 'url' || key === 'path') {
                td.innerHTML = `<a href="${value}" target="_blank" style="color:#60a5fa; text-decoration:none;">${value}</a>`;
            } else {
                td.innerText = value;
            }
            tr.appendChild(td);
        });
        tbody.appendChild(tr);
    });
}