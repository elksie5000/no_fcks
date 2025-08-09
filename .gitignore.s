# For macOS / Linux
echo ".venv/" >> .gitignore
echo "__pycache__/" >> .gitignore

# For Windows (PowerShell)
".venv/" | Out-File -Encoding utf8 -Append .gitignore
"__pycache__/" | Out-File -Encoding utf8 -Append .gitignore