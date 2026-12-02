# Euskarazko chatbota (Ollama + Latxa)

Terminaleko chatbot bat, euskaraz erantzuten duena. Eredu lokal bat erabiltzen du, Ollama bidez exekutatua.

## Konfigurazioa

**1. Eredua.** Hugging Face-n euskararako eredu bat bilatu nuen eta [`HiTZ/Latxa-Llama-3.1-8B-Instruct`](https://huggingface.co/HiTZ/Latxa-Llama-3.1-8B-Instruct) aukeratu nuen: elkarrizketarako eredua (Instruct) da, HiTZ eta UPV/EHU-k garatua, eta euskarazko probetan Llama-3.1-Instruct baino hobea da.

**2. Ollama-n instalatu.** GGUF bertsio kuantizatua (`Q4_K_M`) deskargatu nuen, ordenagailuan kabitzeko:

```powershell
ollama pull hf.co/mradermacher/Latxa-Llama-3.1-8B-Instruct-GGUF:Q4_K_M
```

**3. `chatbot.env`.** Hasieran `llama3.2` zegoen; Latxa-ra aldatu nuen:

```dotenv
API_HOST=ollama
OLLAMA_ENDPOINT=http://localhost:11434/v1
OLLAMA_MODEL=hf.co/mradermacher/Latxa-Llama-3.1-8B-Instruct-GGUF:Q4_K_M
```

**4. Kodea (`03_chat_history_stream.py`).** `utils.py`-k `.env` fitxategia irakurtzen du. Scriptean:

- Sistema-mezua: beti euskaraz erantzuteko eta ez asmatzeko.
- Historia gordetzen da, aurreko galderak kontuan hartzeko.
- Parametroak: `temperature=0.4` (asmatze gutxiago), `max_tokens=600` (erantzunak ez moztea), `top_p=0.95`, `frequency_penalty=0.2` (errepikapenak murrizteko), `stream=True`.

## Exekutatu

```powershell
py -m pip install openai python-dotenv
py .\03_chat_history_stream.py
```

## Emaitzak

`llama3.2`-rekin euskara oso eskasa zen. Latxa-rekin askoz naturalagoa da eta testuingurua mantentzen du. Hala ere, datu zehatzetan akatsak egiten ditu (Athletic Cluba 1890ean sortu zela esan zuen, 1898an sortu zen).

## Segurtasuna

`chatbot.env` ez da GitHub-era igotzen (`.gitignore`-n dago).
