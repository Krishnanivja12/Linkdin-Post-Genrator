# Linkdin-Post-Genrator
AI-powered tool that creates engaging, professional LinkedIn posts in seconds. It uses NLP to analyze tone, topic, and context, helping users craft impactful content that boosts visibility and engagement effortlessly.
<img src="Resources\frontend.png"/>

## Technical Architecture
<img src="Resources\architecture.png"/>
Stage 1: Collect LinkedIn posts and extract Topic, Language, Length etc. from it.<br>
Stage 2: Now use topic, language and length to generate a new post. Some of the past posts related to that specific topic, language and length will be used for few shot learning to guide the LLM about the writing style etc.

## Set-up
1. To get started we first need to get an API_KEY from here: https://console.groq.com/keys.
2. Add .env file in Project root folder
3. Inside `.env` update the value of `GROQ_API_KEY` with the API_KEY you created.
4. Clone Github Repo in your system
    ```commandline
     git clone https://github.com/Krishnanivja12/Linkdin-Post-Genrator.git
    ```
     ```commandline
     cd linkedin-post-generator
    ```
5. Build the Docker image
    ```commandline
     docker build -t linkedin-post-generator .
    ```
6. Run the container
   ```commandline
   docker run --rm --name linkedin-post-gen --env-file .env linkedin-post-generator
    ```







