import unittest
from RanPort.Converters.character_build import clip_selection, playback_groups
from RanPort.Converters.skin_piece import PieceError


def group(name, *bones):
    return dict(name=name, tracks=[dict(bone_name=bone) for bone in bones])


class PlayerClips(unittest.TestCase):
    def test_exact_selection(self):
        clips = [{"reference": "a_m_00_att01.x"}, {"reference": "a_m_00_run.x"}]
        self.assertEqual(clip_selection(clips, []), {0, 1})
        self.assertEqual(clip_selection(clips, ["A_M_00_RUN.X"]), {1})
        for requested in (["run"], ["a_m_00_run.x"] * 2, ["a_m_00_run.cfg"]):
            with self.assertRaises(PieceError):
                clip_selection(clips, requested)

    def test_merge_disjoint_tracks_without_changing_ir(self):
        groups = [group("upper_body", "Bip01_Head", "Bip01_HeadNub"),
                  group("whole_body", "Bip01")]
        merged, skipped = playback_groups(groups, [{"name": "Bip01_Head"}, {"name": "Bip01"}])
        self.assertEqual(skipped, ["Bip01_HeadNub"])
        self.assertEqual([t["bone_name"] for t in merged[1]["tracks"]], ["Bip01", "Bip01_Head"])
        self.assertEqual([len(g["tracks"]) for g in groups], [2, 1])

    def test_unresolvable_or_duplicate_tracks_stay_blocked(self):
        for groups in ([group("upper_body", "Bip01_HeadNub")], [group("upper_body", "Bip01_Nub")],
                       [group("upper_body", "Bip01"), group("whole_body", "Bip01")],
                       [group("whole_body", "Bip01", "Bip01")], [group("whole_body", "Missing")]):
            with self.assertRaises(PieceError):
                playback_groups(groups, [{"name": "Bip01"}])


class PerMeshSkin(unittest.TestCase):
    def test_isolation_keeps_frames_and_exact_container(self):
        from RanPort.Converters.material_slots import isolate_mesh
        from RanPort.Converters.skin_frames import token
        begin, end = b"\x0a\0", b"\x0b\0"
        def obj(kind, name, content=b""):
            return token(kind) + (token(name) if name else b"") + begin + content + end
        face = obj("Frame", "Face", obj("Frame", "", obj("Mesh", "")))
        leg = obj("Frame", "Leg", obj("Mesh", "Trousers"))
        header = b"xof 0303bin 0032"
        self.assertEqual(isolate_mesh(header + face + leg, "Face[Mesh]"),
                         header + face + obj("Frame", "Leg"))
        self.assertEqual(isolate_mesh(header + face + leg, "Trousers"),
                         header + obj("Frame", "Face", obj("Frame", "")) + leg)
        with self.assertRaises(PieceError):
            isolate_mesh(header + face * 2, "Face[Mesh]")
