fly ssh console
rm /data/txqp*
rm /app/static/pdfs/final_report_2026.pdf

fly ssh sftp put ../txqp_data/database/upload.db /data/txqp.db
fly ssh sftp put static/pdfs/final_report_2026.pdf /app/static/pdfs/final_report_2026.pdf

fly ssh console -C "sh -c 'cat > /data/upload.db' < ../txqp_data/upload.db"
fly ssh console -a txqp -C "sh -c 'rm -f /data/txqp.db-wal /data/txqp.db-shm && mv /data/upload.db /data/txqp.db'"