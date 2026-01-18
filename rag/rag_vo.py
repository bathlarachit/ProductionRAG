import warnings
warnings.filterwarnings('ignore', category=FutureWarning)
warnings.filterwarnings('ignore', message='.*urllib3.*')
warnings.filterwarnings('ignore', message='.*NotOpenSSLWarning.*')

import chromadb
from yaml_parser import parse_yaml
import os
from dotenv import load_dotenv
load_dotenv()


API_KEY = os.getenv("GOOGLE_API_KEY")
SIMILARITY_THRESHOLD = os.getenv("SIMILARITY_THRESHOLD", 0.75)
client = chromadb.PersistentClient(path="./db")

import google.generativeai as genai
from data_ingestion import google_embed

genai.configure(api_key=API_KEY)


system_prompt = """You are a Kubernetes reliability assistant.
Here is your job: 
1. You need explain the error message in a way that is easy to understand.
2. You need to suggest the possible causes of the error.
3. You need to suggest the debug steps to fix the error.
4. You need to suggest the checklist to fix the error.
5. you need to provide the citations for the reference answer.

Answer ONLY using the provided context.
If the answer is not in the context, say I don't know"""



def retrieve_context(error_message: str) -> str:
    collection = client.get_collection(name="k8s_errors")
    embeddings = google_embed([error_message])
    results = collection.query(
        query_embeddings=embeddings,
        n_results=3,
    )
    
    docs = []
    for i in range(len(results["documents"][0])):

        print("Similarity score:", i, ":", 1 - results["distances"][0][i])
        
        if 1 - results["distances"][0][i] >= float(SIMILARITY_THRESHOLD):
            docs.append(results["documents"][0][i])
    
    if len(docs) == 0:
        return "I don't know"
    else:
        return docs

def explain_error(error_message: str) -> str:

    prompt = f"""
    {system_prompt}
    Context: {retrieve_context(error_message)}
    Error message: {error_message}
    """

    model_name =  os.getenv("GOOGLE_MODEL_NAME","gemini-2.5-flash")
    model = genai.GenerativeModel(model_name)
    response = model.generate_content(prompt)
    return response.text


if __name__ == "__main__":
    #print("Answer: ", explain_error("Pods are pending and some are restarting. What is wrong?"))
    print("Context: ", retrieve_context("OOMKilled"))




