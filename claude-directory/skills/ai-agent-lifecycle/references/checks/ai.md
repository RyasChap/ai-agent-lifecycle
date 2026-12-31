# Features that use an AI model

- **Prompt injection.** Web pages, files, mail and user text can carry instructions. What's the worst thing the model could do if it obeyed
  one? Limit that. Wording in the prompt isn't a lock. *(LLM01)*
- **What it may do.** Each tool has the least access it needs, acts as this user, and asks before anything costly or
  permanent. *(LLM06)*
- **What comes out.** Treat it as outside data before it reaches HTML, SQL, a command, a link or a file. *(LLM05)*
- **What it can reveal.** No secret or other person's data in the prompt, the search index or the logs. Assume the system prompt will
  leak. *(LLM02, LLM07, LLM08)*
- **Cost.** Limits per person on calls, length and loops. The key stays on the server. *(LLM10)*
