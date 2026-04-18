class TemplateEngine:
    def __init__(self, template):
        self.template = template
        self.variables = {}

    def set_variable(self, name, value):
        self.variables[name] = value

    def render(self):
        result = self.template
        for name, value in self.variables.items():
            result = result.replace(f"{{{{ {name} }}}}", str(value))
        return result


template_engine = TemplateEngine("Salom, {{{ name }}}!")
template_engine.set_variable("name", "Ali")
print(template_engine.render())

template_engine = TemplateEngine("Men {{{ age }}} yoshdaman.")
template_engine.set_variable("age", 25)
print(template_engine.render())

template_engine = TemplateEngine("Men {{{ city }}} shahrida yashayman.")
template_engine.set_variable("city", "Toshkent")
print(template_engine.render())