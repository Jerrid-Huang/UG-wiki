import markdown
md = markdown.Markdown(extensions=['admonition','pymdownx.details','pymdownx.arithmatex','tables','attr_list','md_in_html','pymdownx.superfences','toc'])
a = '''??? note "证明"

    第一段。

    第二段 $$x$$ 行内。

    $$y=1$$
'''
print(md.convert(a))
