import streamlit as st

def render_job(job):
    st.markdown(f"""
        <style>
            .job-card {{
                background: rgba(255, 255, 255, 0.9);  /* slightly transparent white */
                padding: 15px;
                margin-bottom: 15px;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                color: #000000;  /* black text */
            }}
            .job-card h3 {{
                margin: 0 0 5px 0;
                color: #000000; /* black title */
            }}
            .job-card p {{
                margin: 3px 0;
                color: #000000; /* black text */
            }}
            .apply-btn {{
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 12px;
                border-radius: 5px;
                cursor: pointer;
                transition: transform 0.2s;
            }}
            .apply-btn:hover {{
                transform: scale(1.05);
                background-color: #45a049;
            }}
        </style>

        <div class="job-card">
            <h3>{job['title']}</h3>
            <p><b>Company:</b> {job['company']}</p>
            <p><b>Location:</b> {job['location']}</p>
            <a href="{job['link']}" target="_blank">
                <button class="apply-btn">Apply Now</button>
            </a>
        </div>
    """, unsafe_allow_html=True)
