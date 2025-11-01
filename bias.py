from transformers import pipeline

label_map = {
    "LABEL_0": ("Gauche", 0),
    "LABEL_1": ("Centre", 50),
    "LABEL_2": ("Droite", 100)
}

def detect_bias(text):
    bias_pipeline = pipeline("text-classification", model="AndyReas/roberta-news", return_all_scores=True)
    scores = bias_pipeline(text)[0]
    sorted_scores = sorted(scores, key=lambda x: x['score'], reverse=True)
    top_label = sorted_scores[0]['label']
    top_score = sorted_scores[0]['score']
    readable_label, position = label_map.get(top_label, (top_label, 50))
    return readable_label, top_score, position