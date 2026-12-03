from split_data import block_to_block_type, BlockType
class HTMLNode:

    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("to_html method not implemented")
    
    def props_to_html(self):
        html_props_string = ''
        if self.props is None:
            return ''
        for prop in self.props:
            html_props_string += f' {prop}="{self.props[prop]}"'
        return html_props_string
    
    def __repr__(self):
        return (f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})")

    def markdown_to_html_node(markdown):
        split_markdown = block_to_block_type(markdown)

        for block in split_markdown:
            block_type = block.BlockType

            if block_type == BlockType.PARAGRAPH:
                return HTMLNode(block_type)
            elif block_type == BlockType.HEADING:
                return HTMLNode(block_type)
            elif block_type == BlockType.CODE:
                return HTMLNode(block_type)
            # elif block_type == BlockType.QUOTE:
            #     return HTMLNode(block_type)
            elif block_type == BlockType.UNORDERED_LIST:
                return HTMLNode(block_type)
            elif block_type == BlockType.ORDERED_LIST:
                return HTMLNode(block_type)
