# One-text copy

The operator wants one text, not a whole copy.

Write 3 numbered variations of that text only - no headers, no template step, no other fields - as one markdown table
with one row (cells are plain text, no `|` inside a text):

```
| Field | Copy 1 | Copy 2 | Copy 3 |
|---|---|---|---|
| <field name> | <text> | <text> | <text> |
```

The field name is the button or field name as Kinoa gives it (for an in-app), the key (`shop_title`), or `Text` (a
feature setting). The limits of `copy-rules.md` (this folder) apply, and a button text follows the button's action (rule
5). Count the words and characters of each variation before you show it; rewrite one that breaks its limit ("How Rules
Work" is 3 words, too many for a button). Do not show these counts: a cell is only the text. A
`billing` button's text stays empty (no text, no `${price}`): say so in one line instead of writing variations. A push title or text follows
`push-copy.md` (this folder; limits and the count).

Where the text goes decides what you read and how you end. No notes about what you read or why a text fits ("One exact
match", "The button collects a resource, so ...").

- **A field of one of your copies in this chat** ("the Event Rules button of copy 2"): you know the template and the
  button's action from that copy; read nothing. End with `Which text should I put into the copy? Reply with its number.`
  When the operator answers, your result is the whole copy again with that text in its field, same copy number, and one
  plain line `Changed: <field>: "<old>" -> "<new>"`.
- **An in-app named in Kinoa:** find it (`template-step.md` in this folder, "An in-app named in the request") and read
  its template (`kinoa_template_get`) for the field's name, `textLimit` and the button's action. After the variations,
  one line: Operations puts the text into the in-app, with its own preview and approval. No question at the end.
- **A localization key:** read nothing. Write English unless the operator asked for another language. After the
  variations, one line: Localization sets the key's text, with its own preview and approval. No question.
- **A feature setting:** read nothing. After the variations, one line: Operations puts the text into the feature
  setting, with its own preview and approval. No question.
