"""
typing_capture.py

Keystroke Capture Component for TypeGuard AI

Captures:
- Username
- Password
- Key Down Time
- Key Up Time
- Event Timestamp

Returns:
{
    "username": "...",
    "password": "...",
    "events": [...]
}
"""

import json
import streamlit as st
import streamlit.components.v1 as components


class TypingCapture:

    @staticmethod
    def show(height=420):

        html = """
        <!DOCTYPE html>

        <html>

        <head>

        <style>

        body{
            background:transparent;
            font-family:Arial;
            color:white;
        }

        .container{
            width:100%;
        }

        input{

            width:100%;
            padding:14px;
            margin-top:15px;

            border-radius:10px;

            border:none;

            outline:none;

            font-size:18px;

            background:#202020;

            color:white;

        }

        button{

            margin-top:25px;

            width:100%;

            padding:14px;

            border:none;

            border-radius:10px;

            background:#00d084;

            color:white;

            font-size:18px;

            cursor:pointer;

        }

        button:hover{

            background:#00b36b;

        }

        </style>

        </head>

        <body>

        <div class="container">

            <h3>Behavioral Authentication</h3>

            <input
                id="username"
                type="text"
                placeholder="Username"
            >

            <input
                id="password"
                type="password"
                placeholder="Type Password"
            >

            <button onclick="submitData()">
                Authenticate
            </button>

        </div>

        <script>

        let events = [];

        let passwordBox =
            document.getElementById("password");

        passwordBox.addEventListener(

            "keydown",

            function(e){

                events.push({

                    key:e.key,

                    type:"down",

                    time:performance.now()

                });

            }

        );

        passwordBox.addEventListener(

            "keyup",

            function(e){

                events.push({

                    key:e.key,

                    type:"up",

                    time:performance.now()

                });

            }

        );

        function submitData(){

            let username =
                document.getElementById("username").value;

            let password =
                document.getElementById("password").value;

            let payload = {

                username:username,

                password:password,

                events:events

            };

            Streamlit.setComponentValue(payload);

        }

        </script>

        </body>

        </html>
        """

        result = components.html(
            html,
            height=height,
        )

        return result