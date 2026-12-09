# 01: OpenAI Python SDK

```bash
cd 01-python
pip install -r requirements.txt
cp ../.env.example ../.env   # then paste your key into ../.env
python main.py
```

The script reads `../.env` through `python-dotenv` when you run it from this folder. If it can't find your key, run `export P9_API_KEY=sk_p9_...` first.
