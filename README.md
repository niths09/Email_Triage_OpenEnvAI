---
title: Email Triage Env
emoji: 📧
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
---

# Email Triage Environment

A real-world OpenEnv environment where an AI agent learns to triage emails by categorizing, prioritizing, and drafting responses.

## What it does
An AI agent reads emails and must:
- **Categorize** emails: `billing`, `technical`, `general`, `spam`
- **Prioritize** emails: `high`, `medium`, `low`
- **Draft** a response subject line

## 3 Tasks (Easy → Medium → Hard)

| Task | Difficulty | What AI must do | Score |
|------|-----------|-----------------|-------|
| Task 1 | Easy | Correctly categorize email | 0.0 - 1.0 |
| Task 2 | Medium | Categorize + prioritize | 0.0 - 1.0 |
| Task 3 | Hard | Categorize + prioritize + response subject | 0.0 - 1.0 |

## Action Space
```json
{
  "category": "billing | technical | general | spam",
  "priority": "high | medium | low",
  "response_subject": "string (required for hard task)"
}
```

## Observation Space
```json
{
  "email_subject": "string",
  "email_body": "string",
  "task_level": "easy | medium | hard",
  "attempts_remaining": "int",
  "message": "string",
  "reward": "float 0.0-1.0",
  "done": "bool"
}
```

## Reward Function
- **Easy**: 1.0 for correct category, 0.0 otherwise
- **Medium**: 0.6 for category + 0.4 for priority
- **Hard**: 0.5 category + 0.3 priority + 0.2 response quality

## Setup & Run Locally
```bash
pip install -e .
cd server
uvicorn app:app --host 0.0.0.0 --port 7860
```

## Run Inference
```bash
export HF_TOKEN=your_token
export MODEL_NAME=meta-llama/Llama-3.3-70B-Instruct
python inference.py
```

## Deployed Environment
- HF Space: https://huggingface.co/spaces/niths13/email-triage-env
- API Docs: https://niths13-email-triage-env.hf.space/docs
- Health: https://niths13-email-triage-env.hf.space/health

## Baseline Scores
| Episode | Score |
|---------|-------|
| Episode 1 | ~0.75 |
| Episode 2 | ~0.80 |
| Episode 3 | ~0.75 |
| Average | ~0.77 |
