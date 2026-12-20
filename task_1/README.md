# Generative and Agentic AI — Task 1

## 1. Generative AI
- **What it is:** AI that makes new things—like text, code, images, or audio—instead of just sorting data.
- **Vs. normal ML:** Normal ML usually picks a label (like spam or not spam) or a number. GenAI learns patterns so it can write or draw something new.
- **Text vs. numbers:** Words do not sit on a clean number line, and the same word can mean different things. Models fix this by turning text into lists of numbers that capture meaning, tracking word order, and picking from likely next words.
- **Best uses:** Drafting, summarizing, brainstorming, coding help, and reformatting messy text.

## 2. LLMs
- **How text is processed:** Your prompt is chopped into pieces, turned into numbers, passed through layers that compare words to each other, and used to guess the next piece one step at a time.
- **Different answers to the same prompt:** The model scores many possible next words and can pick a runner-up instead of the top one, so repeats can come out differently.
- **Does it really know?** It does not think or have feelings; it spots patterns from training. That lets it sound smart, while still making stuff up when it guesses wrong.

## 3. Tokens and Context
- **Token:** A small chunk of text a model reads—sometimes a full word, part of a word, punctuation, or a space.
- **Context:** Everything the model can see at once in one chat or call (your input plus its reply).
- **Word vs. token:** Not the same. Common short words are often one token, while long or rare words split into a few.
- **Why limits exist:** Longer text takes way more memory and time to process, so models and APIs cap the size.
- **Past the limit:** It does not break forever—the API can reject the request, cut off older text, or stop a reply early.

## 4. Training and Usage
- **Training vs. usage:** Training is the heavy learning phase that shapes the model. Usage (running prompts) just uses what it already learned without changing it.
- **More prompting = more knowledge?** No. Prompting can guide a single answer, but it does not permanently update what the model knows.

## 5. API
- **What it is:** A messenger that lets your code talk to another service over the internet.
- **Request and response:** Your script sends your prompt and key to a web address; the server runs the model and sends back the text.
- **Why use it:** You do not have to run huge servers yourself or manage model updates.
- **Why not just download one?** Big models need heavy hardware and storage, and some are not downloadable at all—though local models still make sense for privacy or offline use.

## Code Setup
1. Install dependency: `pip install python-dotenv`
2. Create a `.env` file inside `gen-ai/task_1/` with `API_KEY=your_key_here` (ignored by git)
3. Run: `python main.py`
