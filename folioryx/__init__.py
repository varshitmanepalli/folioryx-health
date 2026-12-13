from flask import Flask, render_template, request
from werkzeug.exceptions import RequestEntityTooLarge

from .documents import DocumentError, extract_preview

MAX_FILE_BYTES = 10 * 1024 * 1024


def create_app():
    app = Flask(__name__)
    app.config.update(MAX_CONTENT_LENGTH=MAX_FILE_BYTES + 64 * 1024, MAX_FORM_PARTS=4)

    @app.get("/")
    def index():
        return render_template("workspace.html")

    @app.post("/preview")
    def preview():
        upload = request.files.get("document")
        if upload is None or not upload.filename:
            return render_template("workspace.html", error="Choose a document to preview."), 400

        contents = upload.stream.read(MAX_FILE_BYTES + 1)
        if len(contents) > MAX_FILE_BYTES:
            raise RequestEntityTooLarge()

        try:
            document = extract_preview(upload.filename, contents)
        except DocumentError as error:
            return render_template("workspace.html", error=str(error)), 400
        return render_template("workspace.html", document=document)

    @app.post("/sample")
    def sample():
        sample_name = "synthetic-clinic-policy.txt"
        with app.open_resource(f"examples/{sample_name}") as resource:
            document = extract_preview(sample_name, resource.read())
        return render_template("workspace.html", document=document)

    @app.errorhandler(RequestEntityTooLarge)
    def upload_too_large(_error):
        return render_template("workspace.html", error="Choose a file of 10 MiB or less."), 413

    @app.after_request
    def prevent_preview_caching(response):
        response.headers["Cache-Control"] = "no-store"
        return response

    return app
