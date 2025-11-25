# auto_puller.py
import os
import subprocess

# Укажите правильный путь к вашему репозиторию
project_path = r"C:\Users\123\Desktop\My_module"

try:
    # Проверяем существование папки
    if not os.path.exists(project_path):
        print(f"ОШИБКА: Папка {project_path} не существует!")
        exit(1)
    
    # Переходим в папку репозитория
    os.chdir(project_path)
    print(f"Перешли в папку: {os.getcwd()}")
    
    # Проверяем, что это git-репозиторий
    if not os.path.exists(os.path.join(project_path, ".git")):
        print("ОШИБКА: Это не git-репозиторий!")
        exit(1)
    
    # Выполняем git pull
    print("Выполняем git pull...")
    result = subprocess.run(["git", "pull", "origin", "main"], 
                          capture_output=True, text=True)
    
    # Выводим результат
    print("STDOUT:", result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr)
    
    if result.returncode == 0:
        print("Git pull выполнен успешно!")
    else:
        print(f"Ошибка при выполнении git pull. Код: {result.returncode}")
        
except Exception as e:
    print(f"Произошла ошибка: {e}")