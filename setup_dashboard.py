import os
import shutil
import sqlite3
import json
import platform
from datetime import datetime, timedelta

# ==========================================
# PART 1: AUTOMATION (Creates all HTML/CSS/JS)
# ==========================================
def create_website_files():
    print("[*] Creating project folders and website files...")
    folder = "Chrome_Dashboard"
    os.makedirs(folder, exist_ok=True)

    # 1. index.html
    html_code = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Chrome Data Dashboard</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
</head>
<body>
    <div class="sidebar">
        <div class="logo"><i class="fa-brands fa-chrome"></i> Chrome Data</div>
        <button class="nav-btn active" onclick="loadData('top_sites', this)"><i class="fa-solid fa-star"></i> Most Visited</button>
        <button class="nav-btn" onclick="loadData('history', this)"><i class="fa-solid fa-clock-rotate-left"></i> History</button>
        <button class="nav-btn" onclick="loadData('downloads', this)"><i class="fa-solid fa-download"></i> Downloads</button>
        <button class="nav-btn" onclick="loadData('cookies', this)"><i class="fa-solid fa-cookie-bite"></i> Cookies</button>
        <button class="nav-btn" onclick="loadData('logins', this)"><i class="fa-solid fa-key"></i> Saved Logins</button>
        <button class="nav-btn" onclick="loadData('autofill', this)"><i class="fa-solid fa-pen-to-square"></i> Autofill</button>
        <button class="nav-btn" onclick="loadData('extensions', this)"><i class="fa-solid fa-puzzle-piece"></i> Extensions</button>
    </div>

    <div class="main-content">
        <header>
            <h2 id="page-title">Most Visited Sites</h2>
            <div class="status"><i class="fa-solid fa-circle" style="color:#10b981"></i> Local Data Loaded</div>
        </header>
        <div class="table-container">
            <table>
                <thead id="table-head"></thead>
                <tbody id="table-body"></tbody>
            </table>
        </div>
    </div>
    <script src="script.js"></script>
</body>
</html>"""
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(html_code)

    # 2. style.css
    css_code = """* { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
body { display: flex; height: 100vh; background-color: #0f172a; color: #e2e8f0; overflow: hidden; }
.sidebar { width: 260px; background-color: #1e293b; border-right: 1px solid #334155; display: flex; flex-direction: column; padding: 20px 10px; }
.logo { font-size: 22px; font-weight: bold; color: #60a5fa; text-align: center; margin-bottom: 30px; display: flex; align-items: center; justify-content: center; gap: 10px; }
.nav-btn { background: none; border: none; color: #94a3b8; padding: 14px 20px; text-align: left; font-size: 15px; border-radius: 8px; cursor: pointer; transition: all 0.2s; display: flex; align-items: center; gap: 12px; margin-bottom: 5px; }
.nav-btn:hover { background-color: #334155; color: #f8fafc; }
.nav-btn.active { background-color: #3b82f6; color: white; font-weight: 600; box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3); }
.main-content { flex: 1; display: flex; flex-direction: column; }
header { padding: 20px 30px; background-color: #1e293b; border-bottom: 1px solid #334155; display: flex; justify-content: space-between; align-items: center; }
header h2 { color: #f8fafc; font-weight: 600; font-size: 20px; }
.status { font-size: 14px; color: #94a3b8; display: flex; align-items: center; gap: 8px; }
.table-container { padding: 30px; flex: 1; overflow-y: auto; }
table { width: 100%; border-collapse: collapse; background-color: #1e293b; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
th { background-color: #334155; color: #cbd5e1; padding: 15px; text-align: left; font-size: 14px; text-transform: uppercase; letter-spacing: 0.5px; }
td { padding: 14px 15px; border-bottom: 1px solid #334155; color: #e2e8f0; font-size: 14px; word-break: break-all; }
tr:last-child td { border-bottom: none; }
tr:hover { background-color: #26334d; }
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #0f172a; }
::-webkit-scrollbar-thumb { background: #475569; border-radius: 4px; }"""
    with open(os.path.join(folder, "style.css"), "w", encoding="utf-8") as f:
        f.write(css_code)

    # 3. script.js
    js_code = """let chromeData = {};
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
}"""
    with open(os.path.join(folder, "script.js"), "w", encoding="utf-8") as f:
        f.write(js_code)
    
    print("[+] Website files created successfully inside 'Chrome_Dashboard' folder.")

# ==========================================
# PART 2: EXTRACT CHROME DATA
# ==========================================
class ChromeDataExtractor:
    def __init__(self):
        self.system = platform.system()
        self.base_path = self._get_chrome_path()
        self.temp_dir = "temp_chrome_dump"
        self.export_dir = "Chrome_Dashboard"
        self.chrome_epoch = datetime(1601, 1, 1)
        self.all_data = {}

    def _get_chrome_path(self):
        if self.system == "Windows":
            return os.path.expanduser("~") + r"\AppData\Local\Google\Chrome\User Data\Default"
        elif self.system == "Darwin":
            return os.path.expanduser("~") + "/Library/Application Support/Google/Chrome/Default"
        else:
            return os.path.expanduser("~") + "/.config/google-chrome/Default"

    def _chrome_time(self, chrome_time):
        if not chrome_time or chrome_time == 0: return "N/A"
        return (self.chrome_epoch + timedelta(microseconds=chrome_time)).strftime('%Y-%m-%d %H:%M:%S')

    def _copy_db(self, filename, temp_name):
        source = os.path.join(self.base_path, filename)
        dest = os.path.join(self.temp_dir, temp_name)
        if os.path.exists(source):
            try:
                shutil.copy2(source, dest)
                return dest
            except Exception as e:
                # Fallback to system copy if python fails due to lock
                os.system(f'copy "{source}" "{dest}" /Y >nul 2>&1')
                if os.path.exists(dest) and os.path.getsize(dest) > 0:
                    return dest
                return None
        return None

    def run_extraction(self):
        print("[*] Extracting Chrome Data...")
        if not os.path.exists(self.base_path):
            print("[-] Chrome profile not found! Make sure Chrome is installed.")
            return False

        os.makedirs(self.temp_dir, exist_ok=True)
        
        # --- 1. Cookies (The Bulletproof Way) ---
        print("  -> Extracting Cookies...")
        cookies_db = None
        for cookie_path in ["Network/Cookies", "Cookies"]:
            source = os.path.join(self.base_path, cookie_path)
            if os.path.exists(source):
                dest = os.path.join(self.temp_dir, "cookies_temp")
                try:
                    shutil.copy2(source, dest)
                    cookies_db = dest
                    break
                except PermissionError:
                    os.system(f'copy "{source}" "{dest}" /Y >nul 2>&1')
                    if os.path.exists(dest) and os.path.getsize(dest) > 0:
                        cookies_db = dest
                        break
        
        self.all_data["cookies"] = []
        if cookies_db:
            try:
                conn = sqlite3.connect(cookies_db)
                cursor = conn.cursor()
                cursor.execute("SELECT host_key, name, expires_utc, is_secure FROM cookies LIMIT 250")
                self.all_data["cookies"] = [{"host": r[0], "name": r[1], "expires": self._chrome_time(r[2]), "secure": bool(r[3])} for r in cursor.fetchall()]
                conn.close()
                print(f"     [+] Found {len(self.all_data['cookies'])} cookies.")
            except Exception as e:
                print(f"     [-] Error reading cookies: {e}")
        else:
            print("     [-] Cookie file not found or locked.")

        # --- 2. Top Sites ---
        print("  -> Extracting Top Sites...")
        db_path = self._copy_db("Top Sites", "topsites_temp")
        if db_path:
            conn = sqlite3.connect(db_path)
            try:
                self.all_data["top_sites"] = [{"url": r[0], "title": r[1], "rank": r[2]} for r in conn.execute("SELECT url, title, url_rank FROM top_sites ORDER BY url_rank ASC").fetchall()]
            except: self.all_data["top_sites"] = []
            conn.close()

        # --- 3. History & Downloads ---
        print("  -> Extracting History & Downloads...")
        db_path = self._copy_db("History", "history_temp")
        if db_path:
            conn = sqlite3.connect(db_path)
            self.all_data["history"] = [{"url": r[0], "title": r[1], "visits": r[2], "last_visit": self._chrome_time(r[3])} for r in conn.execute("SELECT url, title, visit_count, last_visit_time FROM urls ORDER BY visit_count DESC LIMIT 150").fetchall()]
            self.all_data["downloads"] = [{"path": r[0], "url": r[1], "size": r[2], "time": self._chrome_time(r[3])} for r in conn.execute("SELECT target_path, tab_url, total_bytes, start_time FROM downloads ORDER BY start_time DESC LIMIT 100").fetchall()]
            conn.close()

        # --- 4. Logins ---
        print("  -> Extracting Logins...")
        db_path = self._copy_db("Login Data", "logins_temp")
        if db_path:
            conn = sqlite3.connect(db_path)
            try:
                self.all_data["logins"] = [{"url": r[0], "username": r[1] if r[1] else "(Encrypted/Hidden)"} for r in conn.execute("SELECT origin_url, username_value FROM logins").fetchall()]
            except: self.all_data["logins"] = []
            conn.close()

        # --- 5. Autofill ---
        print("  -> Extracting Autofill...")
        db_path = self._copy_db("Web Data", "webdata_temp")
        if db_path:
            conn = sqlite3.connect(db_path)
            autofill_data = []
            try:
                cursor = conn.execute("SELECT name, value, count FROM autofill LIMIT 100")
                autofill_data = [{"field": r[0], "value": r[1], "count": r[2]} for r in cursor.fetchall()]
            except: pass
            self.all_data["autofill"] = autofill_data
            conn.close()

        # --- 6. Extensions ---
        print("  -> Extracting Extensions...")
        extensions_data = []
        paths_to_check = [os.path.join(self.base_path, "Secure Preferences"), os.path.join(self.base_path, "Preferences")]
        for path in paths_to_check:
            if os.path.exists(path):
                try:
                    with open(path, 'r', encoding='utf-8') as f:
                        prefs = json.load(f)
                        exts = prefs.get("extensions", {}).get("settings", {})
                        for ext_id, details in exts.items():
                            manifest = details.get("manifest", {})
                            name = manifest.get("name", "")
                            if name and not name.startswith("__MSG"):
                                ext_info = {"name": name, "id": ext_id[:15] + "...", "version": manifest.get("version", "N/A"), "status": "Enabled" if details.get("state") == 1 else "Disabled"}
                                if ext_info not in extensions_data:
                                    extensions_data.append(ext_info)
                except Exception: pass
        self.all_data["extensions"] = extensions_data
        print(f"     [+] Found {len(extensions_data)} extensions.")

        # --- Save Data ---
        json_path = os.path.join(self.export_dir, "data.json")
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(self.all_data, f, indent=4)
            
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)
        return True

# ==========================================
# EXECUTE EVERYTHING
# ==========================================
if __name__ == "__main__":
    print("="*60)
    print(" MASTER AUTOMATION SCRIPT ".center(60, "="))
    print("="*60)
    
    # Step 1: Create Website Files
    create_website_files()
    
    # Step 2: Extract Data
    extractor = ChromeDataExtractor()
    success = extractor.run_extraction()
    
    print("\n" + "="*60)
    if success:
        print(" 🎉 SETUP COMPLETE! ".center(60, "="))
        print("="*60)
        print("1. 'Chrome_Dashboard' folder ready hai. Usme 'index.html' open karein.")
        print("2. Agar website pehle se khuli hai, toh browser mein 'Ctrl + F5' dabayein.")
        print("3. Hamesha yaad rakhein: Script chalane se PEHLE Chrome ko Task Manager se band karein.")
    else:
        print("❌ Failed. Check if Chrome is installed.")
    print("="*60)