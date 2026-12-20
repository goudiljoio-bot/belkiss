@echo off
"c:\program files\postgresql\17\bin\psql.exe" --username=postgres --dbname=echo_db --file=seed.sql
pause