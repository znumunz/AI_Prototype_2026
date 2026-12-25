from flask import Flask,  flash, jsonify, redirect, request, render_template, make_response, url_for
import json
import sys
import os

from cv_data import PROFILE, EDUCATION, PROJECTS, HONORS, ACTIVITIES, SKILLS

app = Flask(__name__)

@app.route("/")  #บอกว่าเรียกใช้ web ไหน
def helloworld():
    return "Hello, World! Rungseang"

@app.route("/aiprototype")
def helloKKU():
    return """<h1>AI Prototype</h1> <h2>Department of Statistics, Khon Kaen University</h2>"""

@app.route('/receive_get', methods=['GET'])
def web_service_API_GET():
    msg = request.args.get('msg')
    name = request.args.get('name')
    print(f'the input message from GET is {msg} from {name}.')
    return f'{msg} from {name} received !'

@app.route('/receive_post',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json

    print(inmessage)
    
    json_data = json.dumps({'y': 'received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data

@app.route("/api/RungseangCV")
def RungseangCV_api():
    return jsonify(CV)

@app.route("/RungseangCV")
@app.route("/rungseangcv")   # ใส่ตัวพิมพ์เล็กไว้ด้วย กันพิมพ์ URL ผิดตัวพิมพ์ใหญ่/เล็ก
def rungseang_cv():
    # ถ้าวางรูปไว้ที่ static/img/profile.jpg จะแสดงรูปจริงแทนตัวอักษรย่อ
    has_photo = os.path.exists(os.path.join(app.static_folder, "img", "profile.jpg"))
    return render_template(
        "rungseang_cv.html",
        p=PROFILE,
        education=EDUCATION,
        projects=PROJECTS,
        honors=HONORS,
        activities=ACTIVITIES,
        skills=SKILLS,
        has_photo=has_photo,
    )
    

if __name__ == "__main__":   # run code
    app.run(host='0.0.0.0',debug=True,port=5002)#host='localhost' = run on internet ,port=5001