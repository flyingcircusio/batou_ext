from batou.lib.file import File

from batou_ext.nix import NixFile

TEMPLATE = """\
{ pkgs, lib, ... }:
{
  marker = "{{component.marker}}";
}
"""


def test_nixfile_does_not_template_by_default(root):
    root.component.marker = "EXPANDED-MARKER"
    with open("template.nix", "w") as f:
        f.write(TEMPLATE)
    out = NixFile("out.nix", source="template.nix")
    root.component += out
    root.component.deploy()
    with open(out.path) as f:
        # `{{` is valid inside Nix strings. Without opting in the
        # template must end up on the target verbatim.
        assert f.read() == TEMPLATE


def test_nixfile_is_template_renders_source_like_file(root):
    root.component.marker = "EXPANDED-MARKER"
    with open("template.nix", "w") as f:
        f.write(TEMPLATE)
    out = NixFile("out.nix", source="template.nix", is_template=True)
    reference = File("reference.nix", source="template.nix")
    root.component += out
    root.component += reference
    root.component.deploy()
    with open(out.path) as f:
        rendered = f.read()
    assert rendered == TEMPLATE.replace(
        "{{component.marker}}", "EXPANDED-MARKER"
    )
    with open(reference.path) as f:
        # NixFile renders exactly like plain `File` would.
        assert rendered == f.read()


def test_nixfile_is_template_renders_content(root):
    root.component.marker = "EXPANDED-MARKER"
    out = NixFile(
        "out.nix",
        content='{ marker = "{{component.marker}}"; }',
        is_template=True,
    )
    root.component += out
    root.component.deploy()
    with open(out.path) as f:
        assert f.read() == '{ marker = "EXPANDED-MARKER"; }'
