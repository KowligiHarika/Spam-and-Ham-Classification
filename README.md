# Spam and Ham Classification

**Live demo:** https://spam-ham-classifier-demo.onrender.com

Classifies messages using Naive Bayes and a tiny embedded demonstration dataset. Not a production spam filter.

## Windows setup

```powershell
py -m venv .venv
.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.venv\\Scripts\\python.exe app.py
```

## Tests

```powershell
.venv\\Scripts\\python.exe -m pip install -r requirements-dev.txt
.venv\\Scripts\\python.exe -m pytest
```

Reconstructed learning project. Review, customize and understand the code before presenting it in interviews.
