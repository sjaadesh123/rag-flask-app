from flask import Flask, jsonify, request , url_for , redirect , make_response, render_template, session
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from werkzeug.utils import secure_filename
import os


app = Flask(__name__)
app.secret_key = "ferchece"
app.config.from_object("config")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
jwt = JWTManager(app)
db = SQLAlchemy(app)



class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(50), default="user")

    def __repr__(self):
        return f"<User {self.username}>"
with app.app_context():
    db.create_all()

with app.app_context():
    if not User.query.filter_by(username="aadesh").first():
        admin = User(username="aadesh", password="password123", role="admin")
        db.session.add(admin)
        db.session.commit()



@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    role= request.form.get("role")
    user = User.query.filter_by(username=username).first()
   # return f"{username} {password} {role}"

    if user and user.password == password and user.role==role:
        token = create_access_token(identity=str(user.id))

        response = make_response(redirect(url_for("protected")))
        response.set_cookie(
            "access_token",
            token,
            httponly=True,
            secure=False  # True when using HTTPS
        )
        return response
    return "<h1> invalid login </h1>"

@app.route("/protected")
@jwt_required(locations=["cookies"])
def protected():
    current_user_id = int(get_jwt_identity())
    user = User.query.get(current_user_id)
    current_user=user.username
    user_role=user.role

    if user_role=="admin":
        return """ 
          <style>
      /* General body styling */
      h1 {
  text-align: center;
  color: #2d3748;
  font-size: 28px;
  margin: 0 0 30px 0;
  font-weight: 700;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  margin: 0;
}

/* Form container */
form {
  background: #ffffff;
  padding: 40px 45px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

/* Input fields */
input[type="text"],
input[type="password"],
select {
  width: 100%;
  padding: 12px 15px;
  margin-bottom: 20px;
  border: 2px solid #e1e8ed;
  border-radius: 8px;
  font-size: 15px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  background-color: #f8f9fa;
}

/* Input focus state */
input[type="text"]:focus,
input[type="password"]:focus,
select:focus {
  outline: none;
  border-color: #4a90e2;
  background-color: #ffffff;
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

/* Placeholder styling */
input::placeholder {
  color: #a0aec0;
}

/* Select dropdown */
select {
  cursor: pointer;
  color: #4a5568;
}

select option {
  padding: 10px;
}

/* Submit button */
button[type="submit"] {
  width: 100%;
  padding: 13px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 10px;
}

/* Button hover effect */
button[type="submit"]:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

/* Button active state */
button[type="submit"]:active {
  transform: translateY(0);
}

    </style>
       <form action="/account" method="POST">
          <h1>Create your account</h1>
        <input type="text" name="username" placeholder="Username"><br><br>
        <input type="password" name="password" placeholder="Password"><br><br>
        <select name="role">
          <option value="">-- Select role --</option>
          
          <option value="student"> student</option>
          <option value="teacher"> teacher </option>
        </select><br><br>

        <button type="submit">Login</button>

       </form>

        """
    elif user_role=="teacher":

        return """
        <style>
        form {
    background: white;
    border-radius: 20px;
    padding: 35px;
    margin-bottom: 25px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    border: 2px solid #e2e8f0;
}

form:hover {
    transform: translateY(-3px);
    box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
    border-color: #667eea;
}

h3 {
    font-size: 20px;
    font-weight: 700;
    color: #1e293b;
    margin-bottom: 20px;
    text-align: center;
}

button[type="submit"] {
    width: 100%;
    padding: 16px 30px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 12px;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
}

button[type="submit"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
}

button[type="submit"]:active {
    transform: translateY(0);
}

/* Different color for second form button */
form:nth-of-type(2) button[type="submit"] {
    background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4);
}

form:nth-of-type(2) button[type="submit"]:hover {
    box-shadow: 0 6px 20px rgba(16, 185, 129, 0.6);
}

</style>




        <form action="/notes_upload">
                     <h3> upload notes for students </h3>
                     <button type="submit">upload note </button>

                  </form>
                  <form action="/bot_data">
                     <h3> upload data based on which the bot will reply </h3>
                     <button type="submit">upload content </button>
                  </form>
          """
    elif user_role=="student":
        return """
        <style>
         form {
    background: white;
    border-radius: 20px;
    padding: 40px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
    transition: all 0.3s ease;
    border: 2px solid #e2e8f0;
    text-align: center;
    max-width: 500px;
    margin: 0 auto;
}

form:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 50px rgba(0, 0, 0, 0.15);
    border-color: #667eea;
}

form::before {
    content: "💬";
    display: block;
    font-size: 64px;
    margin-bottom: 20px;
}

h3 {
    font-size: 22px;
    font-weight: 700;
    color: #1e293b;
    margin-bottom: 25px;
    line-height: 1.4;
}

button[type="submit"] {
    width: 100%;
    padding: 18px 40px;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    border: none;
    border-radius: 12px;
    font-size: 18px;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    text-transform: uppercase;
    letter-spacing: 1px;
}

button[type="submit"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
}

button[type="submit"]:active {
    transform: translateY(0);
}

/* Mobile responsive */
@media (max-width: 640px) {
    form {
        padding: 30px 20px;
    }

    form::before {
        font-size: 48px;
    }

    h3 {
        font-size: 18px;
    }

    button[type="submit"] {
        padding: 16px 30px;
        font-size: 16px;
    }
}
        </style>


    <form action="/chat">
        <h3> Chat with your teacher's bot </h3>
       <button type="submit">chat </button>
    </form>

    """



    return "<h1> invalid login</h1>"

@app.route("/bot_data",methods=['GET', 'POST'])
@jwt_required()
def bot_data():
    current_user_id = int(get_jwt_identity())
    user = User.query.get(current_user_id)
    current_user=user.username
    FILE_PATH = "pdfs/"+current_user+".txt"
    if not os.path.exists(FILE_PATH):
        open(FILE_PATH, 'w').close()
    if request.method == 'POST':
        new_content = request.form['content']

        # Write updated content back to file
        with open(FILE_PATH, 'w', encoding='utf-8') as f:
            f.write(new_content)

    # Read file content
    with open(FILE_PATH, 'r', encoding='utf-8') as f:
        content = f.read()

    return render_template('editor.html', content=content)



UPLOAD_FOLDER = 'pdfs'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Allowed file types
ALLOWED_EXTENSIONS = {'pdf'}

# Create uploads folder if not exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS
@app.route("/notes_upload")
def notes_upload():
    return render_template('upload.html')

@app.route('/upload', methods=['POST'])
def upload_pdf():
    if 'pdf' not in request.files:
        return "No file part"

    file = request.files['pdf']

    if file.filename == '':
        return "No selected file"

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)  # safe name
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        return f"File uploaded successfully: {filename}"

    return "Invalid file type (only PDF allowed)"



#from flask import Flask, render_template, request, jsonify
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.document_loaders import PyPDFLoader
import os

pdf_folder = "pdfs"
documents = []

for file in os.listdir(pdf_folder):
    file_path = os.path.join(pdf_folder, file)

    if file.endswith(".pdf"):
        loader = PyPDFLoader(file_path)
        documents.extend(loader.load())

    elif file.endswith(".txt"):
        loader = TextLoader(file_path)
        documents.extend(loader.load())

#import os



# Set API key
os.environ["GROQ_API_KEY"] = "API_KEY"

# Initialize components once (outside route for efficiency)
#loader = TextLoader("ABC.txt")
#documents = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = FAISS.from_documents(docs, embeddings)
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

llm = ChatGroq(model_name="openai/gpt-oss-20b", temperature=0)

prompt = ChatPromptTemplate.from_template("""
Answer the question based only on the context below do not assume your own answers. 

Context:
{context}

Question:
{question}
""")

chain = prompt | llm

@app.route("/chat")
def chat():
    return render_template('chat.html')

@app.route("/ask", methods=['POST'])
def ask():
    data = request.get_json()
    query = data.get('question', '')
    
    if not query:
        return jsonify({'error': 'No question provided'}), 400
    
    # Retrieve docs
    retrieved_docs = retriever.invoke(query)
    context = "\n".join([doc.page_content for doc in retrieved_docs])
    print(context)
    # LLM call
    response = chain.invoke({
        "context": context,
        "question": query
    })
    
    return jsonify({
        'answer': response.content,
        'context': context
    })




@app.route("/")
def home():
    return """
    <style>
      /* General body styling */
      h1 {
  text-align: center;
  color: #2d3748;
  font-size: 28px;
  margin: 0 0 30px 0;
  font-weight: 700;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
h3{
text-align: center;
  color: #2d3748;
  font-size: 20px;
  margin: 0 0 30px 0;
  font-weight: 700;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  
}
body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  margin: 0;
}

/* Form container */
form {
  background: #ffffff;
  padding: 40px 45px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

/* Input fields */
input[type="text"],
input[type="password"],
select {
  width: 100%;
  padding: 12px 15px;
  margin-bottom: 20px;
  border: 2px solid #e1e8ed;
  border-radius: 8px;
  font-size: 15px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  background-color: #f8f9fa;
}

/* Input focus state */
input[type="text"]:focus,
input[type="password"]:focus,
select:focus {
  outline: none;
  border-color: #4a90e2;
  background-color: #ffffff;
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

/* Placeholder styling */
input::placeholder {
  color: #a0aec0;
}

/* Select dropdown */
select {
  cursor: pointer;
  color: #4a5568;
}

select option {
  padding: 10px;
}

/* Submit button */
button[type="submit"] {
  width: 100%;
  padding: 13px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 10px;
}

/* Button hover effect */
button[type="submit"]:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

/* Button active state */
button[type="submit"]:active {
  transform: translateY(0);
}

    </style>
    
    <form action="/login" method="POST">
        <h1>Smart VTOP </h1>
        <input type="text" name="username" placeholder="Username"><br><br>
        <input type="password" name="password" placeholder="Password"><br><br>
        <select name="role">
          <option value="">-- Select role --</option>
          <option value="admin"> admin </option>
          <option value="student"> student</option>
          <option value="teacher"> teacher </option>
        </select><br><br>

        <button type="submit">Login</button>
    
    """
@app.route("/sign_up")
def sign_up():
    return """
    <style>
      /* General body styling */
      h1 {
  text-align: center;
  color: #2d3748;
  font-size: 28px;
  margin: 0 0 30px 0;
  font-weight: 700;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
body {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  margin: 0;
}

/* Form container */
form {
  background: #ffffff;
  padding: 40px 45px;
  border-radius: 12px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

/* Input fields */
input[type="text"],
input[type="password"],
select {
  width: 100%;
  padding: 12px 15px;
  margin-bottom: 20px;
  border: 2px solid #e1e8ed;
  border-radius: 8px;
  font-size: 15px;
  transition: all 0.3s ease;
  box-sizing: border-box;
  background-color: #f8f9fa;
}

/* Input focus state */
input[type="text"]:focus,
input[type="password"]:focus,
select:focus {
  outline: none;
  border-color: #4a90e2;
  background-color: #ffffff;
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

/* Placeholder styling */
input::placeholder {
  color: #a0aec0;
}

/* Select dropdown */
select {
  cursor: pointer;
  color: #4a5568;
}

select option {
  padding: 10px;
}

/* Submit button */
button[type="submit"] {
  width: 100%;
  padding: 13px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin-top: 10px;
}

/* Button hover effect */
button[type="submit"]:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
}

/* Button active state */
button[type="submit"]:active {
  transform: translateY(0);
}

    </style>
       <form action="/account" method="POST">
          <h1>Create your account</h1>
        <input type="text" name="username" placeholder="Username"><br><br>
        <input type="password" name="password" placeholder="Password"><br><br>
        <select name="role">
          <option value="">-- Select role --</option>
          
          <option value="student"> student</option>
          <option value="teacher"> teacher </option>
        </select><br><br>

        <button type="submit">Login</button>

       </form>

    """
@app.route("/account", methods=["POST"])
def account():
    username2= request.form.get("username")
    password2= request.form.get("password")
    role2= request.form.get("role")

    with app.app_context():
      user = User(username=username2, password=password2, role=role2)
      db.session.add(user)
      db.session.commit()
    
    return f"done "

if __name__ == "__main__":
    app.run(debug=True)