# INET 4031 Intro to Systems
# 
# Project: Geometry Calculator Web App
#
# Sample Code for the Python Flask Web App Implementation of the Geometry Calculator
#

from flask import Flask, request, render_template, redirect, url_for
import cylinder
import sphere

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def mainForm():
    if request.method == "POST":

        shape = request.form.get("shape")
        print("Selection:", shape)

        if shape == "sphere":               
            return redirect(url_for("sphereForm"))
        elif shape == "cylinder":          
            return redirect(url_for("cylinderForm"))

    return render_template("index.html") 

@app.route("/cylinder", methods=["GET", "POST"])
def cylinderForm():
    if request.method == "POST":
        radius = request.form.get("rad")
        height = request.form.get("hgt")
        vol = cylinder.volume(int(radius), int(height))  
        return (
            f"User entered Radius {radius} and Height {height}."
            f"<p>The Volume is: {vol}"
        )
    return render_template("cylinder.html")


@app.route("/sphere", methods=["GET", "POST"])
def sphereForm():
    if request.method == "POST":
        radius = request.form.get("rad")
        vol = sphere.volume(int(radius))   
        return (
            f"User entered Radius {radius}."  
            f"<p>The Volume is: {vol}"
        )
    return render_template("sphere.html")   

if __name__ == "__main__":
    app.run(host="0.0.0.0")

