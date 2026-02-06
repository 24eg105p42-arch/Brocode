from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Mock AI Logic (Replacing actual AI calls for this setup)
def generate_creative_content(data):
    idea = data.get("story_idea", "Untitled")
    genre = data.get("genre", "Drama")
    tone = data.get("tone", "Neutral")
    
    # [span_2](start_span)This simulates the Screenplay Generation Engine[span_2](end_span)
    return {
        "screenplay": f"INT. STUDIO - DAY\n\nGenerated for: {idea}\nGenre: {genre}\nTone: {tone}\n\nFADE OUT.",
        "characters": f"NAME: Protagonist\nTRAITS: Driven by {tone}\nARC: Evolves through the {genre} plot.",
        "production": "SCENE 1: Interior Location\nCREW: Camera Op, Sound Mixer\nORDER: Linear.",
        "sound": f"MOOD: {tone}\nSFX: Ambient city noise\nMUSIC: Low-fi {genre} track."
    }

@app.route('/')
def index():
    # [span_3](start_span)Serves the Frontend Interface[span_3](end_span)
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # [span_4](start_span)7.1 Idea Input Module: Accepts story concept[span_4](end_span)
    data = request.get_json()
    
    # [span_5](start_span)7.2 AI Generation Module logic[span_5](end_span)
    results = generate_creative_content(data)
    
    return jsonify({
        "status": "success",
        "data": results
    })

if __name__ == '__main__':
    # [span_6](start_span)Starts the Flask Backend Server[span_6](end_span)
    app.run(debug=True, port=5000)