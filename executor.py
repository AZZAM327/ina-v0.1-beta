import os, shutil, zipfile, requests, json

def execute_action(name):
    index_path = "repo-index.json"
    install_base = os.path.expanduser("~/.ina-packages")
    os.makedirs(install_base, exist_ok=True)

    if not os.path.exists(index_path):
        print("❌ File repo-index.json tidak ditemukan.")
        return

    with open(index_path, "r") as f:
        repo = json.load(f)

    if name not in repo:
        print(f"❌ Paket '{name}' tidak ditemukan.")
        return

    info = repo[name]
    source = info["source"]
    path = info["path"]
    target = os.path.join(install_base, name)

    if source == "local":
        if not os.path.exists(path):
            print("❌ Folder lokal tidak ditemukan.")
            return
        shutil.copytree(path, target)
        print(f"✅ Paket '{name}' berhasil diinstall dari lokal ke {target}")

    elif source == "zip":
        if not os.path.exists(path):
            print("❌ File ZIP tidak ditemukan.")
            return
        if not zipfile.is_zipfile(path):
            print("❌ File bukan ZIP valid.")
            return
        with zipfile.ZipFile(path, "r") as zip_ref:
            zip_ref.extractall(target)
        print(f"✅ Paket '{name}' berhasil diekstrak ke {target}")

    elif source == "url":
        try:
            print(f"🌐 Mengunduh dari: {path}")
            r = requests.get(path)
            filename = path.split("/")[-1]
            os.makedirs(target, exist_ok=True)
            file_path = os.path.join(target, filename)
            with open(file_path, "wb") as f:
                f.write(r.content)

            # Jika ZIP, ekstrak otomatis
            if zipfile.is_zipfile(file_path):
                with zipfile.ZipFile(file_path, "r") as zip_ref:
                    zip_ref.extractall(target)
                os.remove(file_path)
                print(f"✅ ZIP dari URL berhasil diekstrak ke {target}")
            else:
                print(f"✅ File berhasil diunduh ke {file_path}")
        except Exception as e:
            print(f"❌ Gagal download: {e}")

    else:
        print(f"❌ Tipe sumber '{source}' tidak dikenali.")