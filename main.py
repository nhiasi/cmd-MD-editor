from textual import on
from textual.app import App, ComposeResult
from textual.widgets import Markdown, TextArea
from textual.containers import Horizontal


class MDEditor(App[None]):
    CSS = """
    #ui > *{
        width: 1fr;
    }
    """
    def compose(self) -> ComposeResult:
        with Horizontal(id="ui"):
            yield TextArea()
            yield Markdown()



    @on(TextArea.Changed)
    async def update_markdown(self, event: TextArea.Changed):
        await self.query_one(Markdown).update(event.text_area.text)

app = MDEditor()
if __name__ == "__main__":
    app.run()