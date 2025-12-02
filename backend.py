from flask import Flask,render_template,request



app=Flask(__name__)


@app.route("/")
def main():
    return render_template("index.html")

@app.route("/done", methods=["POST"])
def home():
    with open("data.txt","a") as file:
        username=request.form["name"]

        email=request.form["email"]


        message=request.form["message"]


        password=request.form["password"]

        file.write(username+" "+email+" "+message+" "+password+"\n")

    return render_template("registered.html")
@app.route("/view")
def view():
    try:
        with open("data.txt", "r") as f:
            content = f.read()
        return f"<pre>{content}</pre>"
    except:
        return "data.txt not found or empty"



# if __name__ == "__main__":
#     app.run(debug=True)
