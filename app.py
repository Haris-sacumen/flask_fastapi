from flask import Flask, request, jsonify, render_template
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv
import os


load_dotenv()

app = Flask(__name__)


slack_token = os.environ["SLACK_BOT_TOKEN"]
client = WebClient(token=slack_token)


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/channels", methods=["GET"])
def list_channels():
    try:
        response = client.conversations_list()
        channels = [{"id": ch["id"], "name": ch["name"]} for ch in response["channels"]]
        return jsonify(channels)
    except SlackApiError as e:
        return jsonify({"error": e.response["error"]}), 400


@app.route("/channels/create", methods=["POST"])
def create_channel():
    
    channel_name = request.form.get("channel_name")

    if not channel_name:
        return jsonify({"error": "Channel name required"}), 400

    try:
        response = client.conversations_create(name=channel_name)
        return jsonify({"id": response["channel"]["id"], "name": response["channel"]["name"]})
    except SlackApiError as e:
        return jsonify({"error": e.response["error"]}), 400


@app.route("/users", methods=["GET"])
def list_users():
    try:
        response = client.users_list()
        users = [{"id": u["id"], "name": u["name"]} for u in response["members"]]
        return jsonify(users)
    except SlackApiError as e:
        return jsonify({"error": e.response["error"]}), 400


if __name__ == "__main__":
    app.run(debug=True)
