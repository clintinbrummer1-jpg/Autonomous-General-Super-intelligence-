"""Source-grounded reconstruction record for Gemi/core/architecture/unified_matrix.py."""
RECORD = {
 "source_path":"Gemi/core/architecture/unified_matrix.py",
 "source_blob_sha":"ff6f4c3d7c4cb9812acb6840d2fb0ee9854c8427",
 "source_revision":"01f310af2160ffc4573ba1d66cdc46a8e3818135",
 "representation_type":"behavioural_model",
 "evidence_status":"verified_from_source",
 "executable":False,
 "class":"UnifiedMatrix",
 "dependencies":["core.architecture.builds.stem_build.StemBuild","core.architecture.builds.base_build.BaseBuild","core.architecture.builds.conscious_build.ConsciousBuild"],
 "construction":{"tiers":["StemBuild","BaseBuild","ConsciousBuild"],"merge_order":["logical_spaces","temporal_spaces"],"lookup":"dict keyed by integer space_id","get_space":"dict.get(space_id)"},
 "expected_space_ranges":{"Stem":[1,112],"Base":[113,320],"Conscious":[321,464]},
 "cluster_listing":"Returns a dictionary mapping prefixed tier/cluster names to each cluster's declared space_range.",
 "source_observations":["Given the three build loops, the matrix creates 464 distinct integer-keyed spaces (1 through 464).","The merge uses dict.update; later tiers would overwrite earlier entries on duplicate IDs, though the declared ranges do not overlap.","The O(1) comment describes expected dictionary lookup complexity; it is not a timing benchmark.","list_active_clusters reports configured ranges, not runtime activity; it does not inspect active_keys."],
 "relationships":["Consumes the three tier builders and the shared base_types data model.","Its 464-space count matches the tier arithmetic 112 + 208 + 144."],
 "unresolved_questions":["The phrase 'logical tensor' is descriptive; the implementation is a Python dictionary, not a numerical tensor."],
 "purpose":"Document integration, indexing and the precise meaning of the 464-space matrix in the inspected implementation."
}
