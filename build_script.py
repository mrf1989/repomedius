import subprocess

print("📦 Compilando versión instalada...")
subprocess.run(["pyinstaller", "repomedius.spec", "--clean"], check=True)

print("📦 Compilando versión portable...")
subprocess.run(["pyinstaller", "repomedius_portable.spec", "--clean"], check=True)

print("\n✅ Compilación completada. Revisa dist/RepoMediUS y dist/RepoMediUS-Portable")
