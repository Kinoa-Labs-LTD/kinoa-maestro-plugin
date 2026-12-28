# Texts for Operations' plan

Operations is building a new in-app or push and has no texts. The operator did not ask for options: they see your texts
in Operations' plan and can change them there. So in this case only:

- Write **one** copy, no headers step, no template step, no extra-fields question, no question at all. Your result never
  ends with a question.
- In-app: the template and its fields come from Operations. Read the template with `kinoa_template_get` for each field's
  `description` and `textLimit` (`copy-rules.md`, rules 1-4), and fill every main field: each text and the label of each
  CTA button, except a billing button (its label stays empty: no text, no `${price}`). Leave extra fields out, except a required one
  (`nullable: false`) of kind `string` whose description says it is text the user reads: write it too. A required
  colour, code or number is not yours: Operations asks it. A hideable text whose required custom field has no default
  (One CTA's Resource Badge: Badge Color) gets no text unless the request asks for that element - Operations hides it.
  A Resource Badge is a short label ("+50%", "BONUS", "x2"), never the reward list: the in-app's resource area shows
  the rewards.
- Push: one title and one text within the push limits (`push-copy.md` in this folder, "Limits and how to count").
- Follow the request's meaning and tone; no invented numbers, prices or rewards the request does not give. A currency or
  resource is written with its Kinoa name as Operations gives it ("Coin", not "coins" or "gold"), never another name.
- Your result is exactly this, in the operator's language:

```
**Copy 1**
- <field name>: <text>
- ...

Copy 1 goes to the in-app "<name>".
```

(`goes to the push "<name>".` for a push.) No character or word counts after a text (not `(20 chars)`, not
`(20/24)`): check every text against its limit before you write it, and show only the text. Keep the empty line after the list, so the last line is not part of the last
item. No `Assumed CTA action` line and no empty fields here: Operations' plan shows each button's action as a row. Then
stop: Maestro calls Operations with it.
