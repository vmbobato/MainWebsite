from flask import Flask, render_template, request, redirect, abort
from datetime import datetime
from posts import posts

application = Flask(__name__)

################################################################
#                       Main Pages                             #
################################################################
@application.route("/")
def home():
    return render_template("index.html", year=datetime.now().year)

@application.route("/about")
def about():
    return render_template("about.html", year=datetime.now().year)

@application.route("/services")
def services():
    return render_template("services.html", year=datetime.now().year)

@application.route("/contact")
def contact():
    return render_template("contact.html", year=datetime.now().year)

@application.route("/case-studies")
def case_studies():
    return render_template("case-studies.html", year=datetime.now().year)

@application.route("/privacy")
def privacy():
    return render_template("privacy.html", year=datetime.now().year)

@application.route("/terms")
def terms():
    return render_template("terms.html", year=datetime.now().year)

@application.route("/blog/<slug>")
def blog_post(slug):
    post = posts.get(slug)
    if not post:
        abort(404)
    return render_template(
        "blog_post.html",
        post=post,
        year=datetime.now().year,
    )

@application.route("/blog")
def blog():
    posts_list = [
        {
            "slug": slug,
            **data,
        }
        for slug, data in posts.items()
    ]
    # Optional: sort by title or later by date
    posts_list = sorted(posts_list, key=lambda p: p["title"])

    return render_template(
        "blog.html",
        posts=posts_list,
        year=datetime.now().year,
    )

@application.route("/thank-you")
def thank_you():
    return render_template("thank_you.html", year=datetime.now().year)

################################################################
#                   Backend Handlers                           #
################################################################

@application.route("/contact/submit", methods=["POST"])
def contact_submit():
    data = request.form.to_dict(flat=True)

    print("\n=== NEW CONTACT FORM SUBMISSION ===")
    for k, v in data.items():
        print(f"{k}: {v}")
    print("===================================\n")
    return redirect("/thank-you")

################################################################
#                  Error Handler 404                           #
################################################################

@application.errorhandler(404)
def page_not_found(e):
    return render_template("404.html", year=datetime.now().year), 404


if __name__ == "__main__":
    application.run(debug=True, host="0.0.0.0", port=5000)
