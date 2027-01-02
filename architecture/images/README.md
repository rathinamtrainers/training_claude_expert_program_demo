# The document diagrams

One or more per document, named after the document they belong to. `a15.png` is the diagram in
`artefacts/a15_threat_model.md`. The three `d03` to `d05` pictures belong to the application
architecture document, `d06` to `d08` to the deployment document, `d02` to the decision register
and `d01` to the reading order.

The documents already link to these files. Until the pictures are drawn the links are dead, which
is deliberate: the link is written once and the picture drops into place beside it.

The prompts that make them are in `../doc_image_prompts/`, zipped into the image-drop folder as
`claude_expert_program__architecture_documents__images.zip`.

These are diagrams inside documents, not slides. Each has to stay readable at half the width of a
page, which is why each prompt asks for one idea rather than a scene.
