import unittest

from markdownparser import markdown_to_html_node, isolate_container_markers


class TestContainers(unittest.TestCase):
    def test_single_container(self):
        md = "::: note\nSome **bold** text\n:::"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><div class="note"><p>Some <b>bold</b> text</p></div></div>',
        )

    def test_blocks_before_and_after(self):
        md = "# Title\n\n::: box\ninside\n:::\n\noutside"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><h1>Title</h1><div class="box"><p>inside</p></div><p>outside</p></div>',
        )

    def test_several_blocks_inside(self):
        md = "::: box\n## Heading\n\n- one\n- two\n:::"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><div class="box"><h2>Heading</h2><ul><li>one</li><li>two</li></ul></div></div>',
        )

    def test_nested_containers(self):
        md = "::: outer\n::: inner\ntext\n:::\nafter\n:::"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><div class="outer"><div class="inner"><p>text</p></div><p>after</p></div></div>',
        )

    def test_two_class_names(self):
        md = "::: stage wide\ntext\n:::"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><div class="stage wide"><p>text</p></div></div>',
        )

    def test_unclosed_container_raises(self):
        with self.assertRaises(ValueError):
            markdown_to_html_node("::: box\ntext")

    def test_close_without_open_raises(self):
        with self.assertRaises(ValueError):
            markdown_to_html_node("text\n\n:::")

    def test_empty_container_raises(self):
        with self.assertRaises(ValueError):
            markdown_to_html_node("::: box\n:::")

    def test_markers_inside_code_block_are_kept(self):
        md = "```\n::: box\ntext\n:::\n```"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><pre><code>::: box\ntext\n:::\n</code></pre></div>",
        )

    def test_isolate_adds_blank_lines(self):
        self.assertEqual(isolate_container_markers("::: box\ntext\n:::"), "\n::: box\n\ntext\n\n:::\n")

    def test_page_without_containers_is_unchanged(self):
        md = "# Title\n\nA paragraph"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><h1>Title</h1><p>A paragraph</p></div>",
        )


if __name__ == "__main__":
    unittest.main()


class TestContainerIds(unittest.TestCase):
    def test_id_and_classes(self):
        html = markdown_to_html_node("::: project flip #chess\nText\n:::").to_html()
        self.assertEqual(html, '<div><div class="project flip" id="chess"><p>Text</p></div></div>')

    def test_id_only(self):
        html = markdown_to_html_node("::: #top\nText\n:::").to_html()
        self.assertEqual(html, '<div><div id="top"><p>Text</p></div></div>')

    def test_two_ids_raise(self):
        with self.assertRaises(ValueError):
            markdown_to_html_node("::: item #a #b\nText\n:::")
