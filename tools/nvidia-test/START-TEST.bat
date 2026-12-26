@echo off
title Graphics card test
if not exist "%~dp0Check.cs" echo Please unzip the whole folder first, then start again. & pause & exit /b 1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0test.ps1"
if not defined CI pause
