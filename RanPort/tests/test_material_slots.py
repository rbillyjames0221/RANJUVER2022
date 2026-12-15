import unittest
from RanPort.Converters.material_slots import source_slots,primitive_slots
from RanPort.Converters.skin_piece import PieceError
from RanPort.Converters.character_build import select_mesh, remove_external_images

class MaterialSlotsTests(unittest.TestCase):
    def fixture(self):
        return b'xof 0303txt 0032\nFrame Body { Mesh M { 0;0; MeshMaterialList {2;2;0,1;; Material Cloth {1.0;1.0;1.0;1.0;;0;0;0;0;;0;0;0;;TextureFilename {"cloth.dds";}} Material Metal {1.0;1.0;1.0;1.0;;0;0;0;0;;0;0;0;;TextureFilename {"metal.dds";}} } } }'
    def test_original_order(self):
        self.assertEqual(source_slots(self.fixture(),"M"),[{"name":"Cloth","texture":"cloth.dds"},{"name":"Metal","texture":"metal.dds"}])
    def test_reordered_export(self):
        model={"meshes":[{"primitives":[{"material":1},{"material":0}]}],"materials":[{"name":"Cloth"},{"name":"Metal"}]}
        self.assertEqual(primitive_slots(model,0,source_slots(self.fixture(),"M")),{0:1,1:0})
    def test_ambiguous_export_fails(self):
        model={"meshes":[{"primitives":[{"material":0}]}],"materials":[{"name":"unproved"}]}
        with self.assertRaises(PieceError):primitive_slots(model,0,source_slots(self.fixture(),"M"))
    def test_exact_container(self):
        model={"nodes":[{"mesh":0},{"name":"M","mesh":1,"skin":0},{"name":"helper","mesh":2,"skin":1}],"meshes":[{},{"name":"M"},{}]}
        self.assertEqual(select_mesh(model,"M"),1)
        self.assertNotIn("mesh",model["nodes"][0])
        self.assertNotIn("mesh",model["nodes"][2])

    def test_anonymous_child_requires_source_evidence(self):
        native=self.fixture().replace(b"Mesh M {",b"Frame { Mesh {")+b" }"
        model={"nodes":[{"name":"Body","mesh":0,"skin":0}],"meshes":[{}]}
        with self.assertRaises(PieceError):select_mesh(model,"Body[Mesh]",self.fixture())
        self.assertEqual(select_mesh(model,"Body[Mesh]",native),0)

    def test_external_image_removal_preserves_override(self):
        model={"images":[{"uri":"unused.dds"},{"bufferView":4,"mimeType":"image/png"}],
               "textures":[{"source":0},{"source":1}],
               "materials":[{"pbrMetallicRoughness":{"baseColorTexture":{"index":1}},
                             "normalTexture":{"index":0}}]}
        self.assertEqual(remove_external_images(model),["unused.dds"])
        self.assertNotIn("normalTexture",model["materials"][0])
        self.assertEqual(model["materials"][0]["pbrMetallicRoughness"]["baseColorTexture"]["index"],0)
        self.assertEqual(model["textures"],[{"source":0}])
        self.assertEqual(model["images"][0]["bufferView"],4)
