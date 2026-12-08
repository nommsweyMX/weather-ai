@echo off
rem Opens the AI Solution Showcase landing page in Chrome, or in the default browser when Chrome is not installed.
rem Nothing is installed or changed; this only opens index.html from this folder.
start "" chrome "%~dp0index.html" 2>nul || start "" "%~dp0index.html"
