
from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI()

generator = pipeline('text-generation', model='gpt2') 

class Query(BaseModel):
    pergunta: str

@app.post('/perguntar')
def perguntar(q: Query):
    prompt = f"Você é um assistente para uma construtora. Responda objetivamente.\nPergunta: {q.pergunta}\nResposta:"
    res = generator(prompt, max_length=150, do_sample=False)
    return {'resposta': res[0]['generated_text'].replace(prompt, '').strip()}

