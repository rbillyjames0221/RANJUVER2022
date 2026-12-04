# Client UI and SQL content reference

UI layouts are parsed using the existing repository's byte decoder where needed. Exact ID matches and filename matches are candidates, not a runtime call graph. No asset bytes, SQL bodies, or account records are published.

## Coverage

| Metric | Count |
|---|---:|
| controls | 2925 |
| controls_with_literal_source_match | 2183 |
| controls_with_texture_candidate | 1307 |
| missing_list_entries | 0 |
| parsed_xml | 31 |
| sql_declaration_candidates | 146 |
| sql_scripts_read | 19 |
| textured_controls | 1329 |
| unique_control_ids | 2813 |
| unique_ids_with_literal_source_match | 2095 |
| xml_errors | 10 |
| xml_files | 41 |

## Layouts

| Layout | List flag | Parsed as | Controls |
|---|---|---|---:|
| [uiextcfg.xml](UI-01.md) | NOR | plain | 674 |
| [_outer_selectcharacterwindow.xml](UI-02.md) | ENC | encoded | 73 |
| [_outer_createcharacterwindow.xml](UI-03.md) | ENC | encoded | 167 |
| [_outer_register.xml](UI-04.md) | ENC | encoded | 45 |
| [_inner_hwoptionwindow.xml](UI-05.md) | ENC | encoded | 119 |
| [_inner_npcshop.xml](UI-06.md) | ENC | encoded | 94 |
| [_inner_itempreview.xml](UI-07.md) | ENC | encoded | 24 |
| [_inner_vehiclewindow.xml](UI-08.md) | ENC | encoded | 38 |
| [_inner_boxcontents.xml](UI-09.md) | ENC | encoded | 29 |
| [_inner_competitionui.xml](UI-10.md) | ENC | encoded | 165 |
| [_inner_pvptyranny.xml](UI-11.md) | ENC | encoded | 131 |
| [_inner_npcexchange.xml](UI-12.md) | ENC | encoded | 28 |
| [_inner_productui.xml](UI-13.md) | ENC | encoded | 103 |
| [_inner_student_record_ui.xml](UI-14.md) | ENC | encoded | 9 |
| [_inner_activityui.xml](UI-15.md) | ENC | encoded | 66 |
| [_inner_modern_quest.xml](UI-16.md) | ENC | encoded | 67 |
| [_inner_character_info_view.xml](UI-17.md) | ENC | encoded | 162 |
| [_inner_bike_color_change.xml](UI-18.md) | ENC | encoded | 48 |
| [_inner_petwindow.xml](UI-19.md) | ENC | encoded | 80 |
| [_inner_change_scale_card.xml](UI-20.md) | ENC | encoded | 10 |
| [_inner_item_color_window.xml](UI-21.md) | ENC | encoded | 28 |
| [_inner_change_school_card.xml](UI-22.md) | ENC | encoded | 20 |
| [_inner_item_transfer.xml](UI-23.md) | ENC | encoded | 33 |
| [_inner_pvpschoolwars.xml](UI-24.md) | ENC | encoded | 105 |
| [_inner_pvpcdm.xml](UI-25.md) | ENC | encoded | 18 |
| [_inner_pvpcapturetheflag.xml](UI-26.md) | ENC | encoded | 113 |
| [_inner_car_color_window.xml](UI-27.md) | ENC | encoded | 28 |
| [_inner_info_window.xml](UI-28.md) | ENC | encoded | 4 |
| [_inner_modern_character_window.xml](UI-29.md) | ENC | encoded | 329 |
| [_inner_modern_inventory_window.xml](UI-30.md) | ENC | encoded | 48 |
| [_petstyle.xml](UI-31.md) | ENC | encoded | 67 |

[Reverse control-ID index](UI_CONTROL_INDEX.md) · [SQL declaration index](SQL_OBJECTS.md)

## Missing list entries / parse failures

- Parse failure: uiinnercfg01.xml (NOR): not parseable as INTERFACE
- Parse failure: uiinnercfg02.xml (NOR): not parseable as INTERFACE
- Parse failure: uiinnercfg03.xml (NOR): not parseable as INTERFACE
- Parse failure: uioutercfg.xml (NOR): not parseable as INTERFACE
- Parse failure: _inner_equipment_lock.xml (ENC): not parseable as INTERFACE
- Parse failure: gameextext.xml (unlisted): not parseable as INTERFACE
- Parse failure: gameintext.xml (unlisted): not parseable as INTERFACE
- Parse failure: gameword.xml (unlisted): not parseable as INTERFACE
- Parse failure: launcher.xml (unlisted): not parseable as INTERFACE
- Parse failure: servertext.xml (unlisted): not parseable as INTERFACE

Unlisted XML files are documented but are not assumed to be loaded. Unmatched IDs may be dynamically constructed or unused; unmatched textures may use alternate names or packages. SQL scripts are only read if hydrated; backup files are not restored.
