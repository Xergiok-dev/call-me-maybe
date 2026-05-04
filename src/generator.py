from src.models import FunctionCall, FunctionDefinition
from llm_sdk import Small_LLM_Model
from typing import List


def generate_function_call(
    prompt: str,
    functions: List[FunctionDefinition],
    model: Small_LLM_Model
) -> FunctionCall:
    fn_descriptions = ""
    for fn in functions:
        fn_descriptions += f"- {fn.name}: {fn.description}\n"
    
    llm_prompt = f"""You are a function calling assistant.
Available functions:
{fn_descriptions}
User request: {prompt}
Which function should be called? Respond with only the function name: """
    # Encoder le prompt en token IDs
    input_ids = model.encode(llm_prompt)
    
    # Les noms de fonctions valides
    valid_fn_names = [fn.name for fn in functions]
    
    # Générer token par token
    generated = ""
    while True:
        logits = model.get_logits_from_input_ids(input_ids)
        # Trouver les tokens valides (ceux qui continuent un nom de fonction)
        # Mettre -inf aux invalides
        # Prendre le token avec le score max
        # Ajouter à input_ids et à generated
        # Arrêter quand generated est un nom de fonction complet