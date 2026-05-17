from flask import send_file
from flask import Flask,render_template,request
# We are importing secure-filename function so that hackers cant upload sneaky filenames
from werkzeug.utils import secure_filename
app=Flask(__name__)
import pandas
import geopy
from geopy.geocoders import ArcGIS

@app.route('/')
def upload():
    return render_template("upload_page.html", btn=None)

@app.route('/submit' , methods=["POST"])
def submit():
    global address_file
    if request.method=="POST":
        
        address_file=request.files["address_file"]
        address_file.save(secure_filename("uploaded"+address_file.filename))
        df=pandas.read_csv("uploaded"+address_file.filename)
       
        #Backend-Function
        if any(col.lower() == "address" for col in df.columns):
            arc=ArcGIS()
            df["Location"]=df["Address"].apply(arc.geocode)
            df["Latitude"] = df["Location"].apply(lambda x: x.latitude if x != None else "none")
            df["Longitude"] = df["Location"].apply(lambda x: x.longitude if x != None else "none")
            df.to_csv("uploaded"+address_file.filename)
            return render_template("upload_page.html", btn="download_button.html")
        else:
            return render_template("upload_page.html", text="File Does Not Have address or Address column!!!"
                                   ,btn=None)
 
@app.route("/success")
def success():
    return render_template("success_page.html")
   
@app.route("/download_file")
def download_file():
    return send_file("uploaded"+address_file.filename,download_name="coordinate.csv",as_attachment=True)
    

    
    
if __name__=="__main__":
    app.debnug=True
    app.run()