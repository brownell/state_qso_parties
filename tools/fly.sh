curl -s https://laqp.fly.dev/health > /dev/null
sleep 3
flyctl ssh console << EOF
    rm /data/txqp*
    rm /app/static/pdfs/final_report_2026.pdf
EOF

fly ssh sftp put ../txqp_data/database/upload.db /data/txqp.db
fly ssh sftp put static/pdfs/final_report_2026.pdf /app/static/pdfs/final_report_2026.pdf