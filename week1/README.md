# Week 1: Tiny Template Engine

## Brief

Write `render(template, data)` that fills placeholders from nested data. Support `{{ name }}`, dotted paths such as `{{ user.address.city }}`, and filters after a pipe: `upper`, `lower`, `default:"text"` and `raw`. Output is HTML-escaped (`& < > " '`) unless the `raw` filter is used. A missing value renders as an empty string, unless a default is given.

```text
template: Hi {{ user.name | upper }}, you have {{ count | default:"0" }} new {{ thing }}.
data:     {"user": {"name": "Ada"}, "thing": "<b>messages</b>"}
output:   Hi ADA, you have 0 new &lt;b&gt;messages&lt;/b&gt;.
```

## Constraints

No template libraries. Decide what an unclosed `{{` does and write the decision down.

## Stretch

Add `{% if x %}...{% endif %}` and `{% for item in items %}...{% endfor %}`. Or do the whole thing without regular expressions.

## Traps

- Escaping must happen after the filters, not before.
- Whitespace inside braces.
- A default value that contains a pipe character.
- A path whose first segment is missing.
