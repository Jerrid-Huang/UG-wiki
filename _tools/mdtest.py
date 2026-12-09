import markdown
md = markdown.Markdown(extensions=['admonition','pymdownx.details','pymdownx.arithmatex','tables','attr_list','md_in_html','pymdownx.superfences'])
a = '''!!! abstract "T"

    para1

    $$x$$

    para2
'''
b = '''!!! abstract "T"
    para1
    
    $$x$$
    
    para2
'''
print('--- A (empty lines) ---'); print(md.convert(a)); md.reset()
print('--- B (4-space lines) ---'); print(md.convert(b))
