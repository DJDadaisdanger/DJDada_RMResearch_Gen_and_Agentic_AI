# Generative and Agentic AI — Task 1

## 1. Generative AI

**Q: What is Generative AI?**  
A: AI that makes new things—like text, code, images, or audio—instead of just sorting data.

**Q: How is it different from normal ML?**  
A: Normal ML usually picks a label (like spam or not spam) or a number. GenAI learns patterns so it can write or draw something new.

**Q: What happens when predicting text like numbers, and how do models fix it?**  
A: Words do not sit on a clean number line, and the same word can mean different things. Models fix this by turning text into lists of numbers that capture meaning, tracking word order, and picking from likely next words.

**Q: Where is Generative AI best used?**  
A: Drafting, summarizing, brainstorming, coding help, and reformatting messy text.

## 2. LLMs

**Q: How is text processed in an LLM?**  
A: Your prompt is chopped into pieces, turned into numbers, passed through layers that compare words to each other, and used to guess the next piece one step at a time.

**Q: Why can the same prompt give different answers?**  
A: The model scores many possible next words and can pick a runner-up instead of the top one, so repeats can come out differently.

**Q: Does the model really know the answer?**  
A: It does not think or have feelings; it spots patterns from training. That lets it sound smart, while still making stuff up when it guesses wrong.

## 3. Tokens and Context

**Q: What is a token?**  
A: A small chunk of text a model reads—sometimes a full word, part of a word, punctuation, or a space.

**Q: What is context?**  
A: Everything the model can see at once in one chat or call (your input plus its reply).

**Q: Is a word the same as a token?**  
A: Not the same. Common short words are often one token, while long or rare words split into a few.

**Q: Why do limits exist?**  
A: Longer text takes way more memory and time to process, so models and APIs cap the size.

**Q: What happens if you go past the limit?**  
A: It does not break forever—the API can reject the request, cut off older text, or stop a reply early.

## 4. Training and Usage

**Q: What is the difference between training and usage?**  
A: Training is the heavy learning phase that shapes the model. Usage (running prompts) just uses what it already learned without changing it.

**Q: Does prompting a model more improve its knowledge?**  
A: No. Prompting can guide a single answer, but it does not permanently update what the model knows.

## 5. API

**Q: What is an API?**  
A: A messenger that lets your code talk to another service over the internet.

**Q: How do the request and response work?**  
A: Your script sends your prompt and key to a web address; the server runs the model and sends back the text.

**Q: Why use an API?**  
A: You do not have to run huge servers yourself or manage model updates.

**Q: Why not just download a model instead?**  
A: Big models need heavy hardware and storage, and some are not downloadable at all—though local models still make sense for privacy or offline use.

## Code Setup

1. Install dependency: `pip install python-dotenv`
2. Create a `.env` file inside `task_1/` with `API_KEY=your_key_here` (ignored by git)
3. Run: `python main.py`
