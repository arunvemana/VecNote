from llama_cpp import Llama
from VecNote.config import  setting


def generate_context(raw_text,model_path):
    # llm = Llama(model_path="smollm-135m-q4_k_m.gguf", verbose=True)
    try:
        llm = Llama(model_path=str(model_path.resolve()), verbose=False,n_ctx=2048)
        print(raw_text)
        prompt = f"Summarize the notes into a descriptive paragraph for search indexing.{raw_text}\n:"
        # prompt = (f"[{raw_text}]\nSummary:")
        output = llm(prompt, max_tokens=100,temperature=0,stop=["###"],)
        print(output)
        return output["choices"][0]["text"].strip()
    except Exception as e:
        print(e)



# print(generate_context("netflix account:-\narunsai4b6@gmail.com\npassword:it'smeButnotme"))

