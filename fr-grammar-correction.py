from happytransformer import HappyTextToText, TTSettings

# Load the model
happy_tt = HappyTextToText("T5", "./models/t5")

# Generation parameters
args = TTSettings(num_beams=5, min_length=1)


def correct_text(text: str) -> str:
    """
    Corrects French text (grammar, accents, spelling)
    """
    prompt = "grammar: " + text
    result = happy_tt.generate_text(prompt, args=args)
    return result.text


# Example usage
text = "je suis aller a paris hier avec mes amis ont a visité le musee du louvre et apres on est aller manger des pizza italienne. le vehicule a tombe encontrebas mais heureusement personne a ete blessé. jespere que tu va bien et que tu profite bien de tes vacances en france cest vraiment magnifique ici on a vu beaucoup de chose incroyable et interessant."
print(correct_text(text))