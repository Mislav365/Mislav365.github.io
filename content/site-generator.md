# Static site generator

_Python, standard library only. 104 unit tests._

This site is written as Markdown files. A generator I wrote turns them into the HTML pages you are reading. There is no framework behind it.

## How it works

1. The Markdown text is split into blocks: headings, paragraphs, lists, quotes and code.
2. Inside each block, the inline syntax (bold, italic, code, links, images) is split into a flat list of text nodes. Styles can nest, so text can be bold and italic at once.
3. The text nodes become a tree of HTML nodes. Leaf nodes hold text, parent nodes hold children.
4. The tree renders itself to an HTML string, which is dropped into a page template.
5. Links are rewritten for the address the site is hosted at, so the same source works at a domain root or in a subfolder.

## Layout containers

Markdown alone gives one column of text. To lay a page out, a block of content can be wrapped in a named container, and containers can be nested. The generator turns each one into an element with that name as its class, and the stylesheet does the rest. The two-column project rows and the dark picture panels on this site are all containers.

```
::: stage
![A plot](/images/plot.png)
_Its caption_
:::
```

```
text = "This is **bold** and a [link](https://example.com)"
nodes = text_to_textnodes(text)
```

That call returns four nodes: plain text, bold text, plain text, and a link.

## What it does not do

It has no nested lists, it flattens the indentation inside code blocks, and it does not escape HTML characters in text. I know where each of those lives in the parser, and they are next on the list.

_Started as a guided project on Boot.dev and extended since, most recently with layout containers for this site._

::: next
[Next project: a to-do app that plays like a role-playing game](/todo-app.html)
[All projects](/index.html)
:::
