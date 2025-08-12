from flask import Flask, request, jsonify, render_template
import os
from PyPDF2 import PdfReader

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Predefined questions and answers
QA_PAIRS = {
    "what is rheumatoid arthritis": "Rheumatoid arthritis (room-a-toyd arth-rye-tus) is a long-term condition that can cause pain, swelling, and stiffness in your joints. Rheumatoid arthritis is an autoimmune condition. This means that the immune system mistakenly attacks healthy tissues in your body, rather than germs or viruses. If untreated, this can damage your joints, cartilage, and nearby bones.",
    "where can i find out more": "If you’ve found this information useful, you might be interested in other titles from our range. You can download all of our booklets from our website www.versusarthritis.org or order them by contacting our Helpline. If you wish to order by post, please see our address below.\n\nBulk orders:\nFor bulk orders, please contact our warehouse, APS, directly to place an order:\nPhone: 0800 515 209\nEmail: info@versusarthritis.org",
    "how can i manage my symptoms": "Flare-ups:\nWhen your symptoms come back or get worse, this is known as a flare-up or a flare. These can happen at any time, but it often happens at times when you’ve been stressed or had an infection. Over time, you may get better at noticing the early signs of a flare-up. But if you’re having regular flare-ups, you should talk to your doctor because they might need to look at your treatment.\n\nHere are a few things you can do to help yourself during a flare-up:\n• Keep taking your medication at the doses you’ve been prescribed.\n• Do gentle exercises to help reduce stiffness.\n• Use a hot water bottle or heat pad.\n• Put cold items on your joint – for example, a bowl of cold water with ice cubes, a pack of frozen peas wrapped in a towel, or a damp towel that has been kept in the fridge.\n• Let people around you know, so they can give you a helping hand.\n\nKeeping active:\nIt can be hard to keep moving if you have arthritis. Many people worry that they’ll hurt themselves or further damage their joints. But the truth is staying as active as possible could actually help your symptoms.\nKeeping moving will make your muscles strong, your joints mobile, and help to improve symptoms such as fatigue and pain. Plus, it’s good for your mental health.\nIf you’re new to exercise or haven’t exercised in a while, you might feel a bit sore the first few times you try it. But, if you stick with it, it will get easier.",
    "what causes rheumatoid arthritis": "Age, sex, genes, weight, smoking.",
    "what interests you about this particular job": "Show that you know exactly what this job entails, why you’d enjoy it, and how well-equipped you are to take it on. As with the previous answer, link the role to your career ambitions and goals, outlining why it suits you so well at this stage in your career. Make it clear that you’re aware of the challenges involved, and that you’re excited about facing them. And be sure to focus on what you have to offer, as well as how you’re hoping to benefit in return.",
    "tell me about yourself": "Give a clear, concise and compelling outline of who you are and what you’ve achieved. Let your interviewer see something of your personality and interests, and explain to them why you believe that you’re the person they’re looking for. However, avoid getting bogged down in too much personal detail at this stage. Instead, focus on the key skills and experience that you have that are relevant to this job. A good tactic is to discuss your present, your past, and your future. Start by summarizing your current position. Then, fill in details of skills that you’ve gained from previous roles. Finally, explain how this new job represents your ideal next step. If possible, include one or two specific, measurable achievements, such as improvements that you’ve delivered or performance targets that you’ve exceeded. Use this question as an opportunity to demonstrate how you are ideally suited to this role. And show your confidence and enthusiasm from the start.",
    "what is your greatest professional achievement": "The best example that you can give here will be something that relates to the job you’re applying for. Think of an achievement that you’re genuinely proud of. That way, you’ll show your passion for the job, your high professional standards, and a clear understanding of what real achievement means in your field. Prepare a few examples, so that you can choose one that showcases something that you haven’t had a chance to address already. And explain them using the STAR method. This should cover:\n• The Situation that you were in.\n• The Task that you had to accomplish.\n• The Actions that you took.\n• Your successful Results.",
    "how good are you in a crisis": "This question allows you to define what a crisis is in your role or industry, and to outline the skills that you’ve developed to handle one if it occurs. Use a couple of carefully chosen examples to demonstrate key strengths, such as clearheadedness, initiative, problem solving, and common sense. This is also a chance to show that you have the confidence and the interpersonal skills needed to lead others through difficult times."
}

# Function to answer questions based on predefined QA pairs
def answer_question(question):
    """
    Returns the answer for a predefined question.
    If the question is not found, returns a default message.
    """
    question = question.lower().strip()
    return QA_PAIRS.get(question, "I don't have an answer for that question.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    if file and file.filename.endswith('.pdf'):
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        # Extract text from PDF
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text()

        return jsonify({"text": text})
    else:
        return jsonify({"error": "Invalid file type"}), 400

@app.route('/ask', methods=['POST'])
def ask_question():
    data = request.json
    question = data.get('question')

    if not question:
        return jsonify({"error": "Missing question"}), 400

    # Use the predefined QA pairs to answer the question
    answer = answer_question(question)
    return jsonify({"answer": answer})

if __name__ == '__main__':
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(debug=True)