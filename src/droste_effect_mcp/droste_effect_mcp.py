"""
Droste Effect Visual Vocabulary MCP Server
===========================================

Three-layer architecture:
  Layer 1 (Zero-cost): Deterministic taxonomy lookup, enum validation, parameter extraction
  Layer 2 (Zero-cost): Compositional mapping via olog morphisms  
  Layer 3 (LLM synthesis): Single creative call for final prompt construction

Domain decomposition:
  The Droste effect decomposes into four independent categorical axes,
  each with a finite, enumerable taxonomy. Composition is functorial —
  any valid selection from each axis produces a valid Droste configuration.
"""

from fastmcp import FastMCP
from enum import Enum
from typing import Optional, Dict, List, Tuple
from pydantic import BaseModel, Field
import numpy as np

mcp = FastMCP("droste_effect_mcp")


# ============================================================
# LAYER 1: Deterministic Taxonomies (zero-cost)
# ============================================================

class RecursionDepth(str, Enum):
    """How many levels of self-reference are visible."""
    SINGLE = "single"          # One nested frame (most common in modern ads)
    DOUBLE = "double"          # Two levels — original + nested + nested-nested
    TRIPLE = "triple"          # Three levels — approaching infinite suggestion
    INFINITE = "infinite"      # Vanishing-point recursion (classic Droste)
    BROKEN = "broken"          # Recursion deliberately interrupted at a level


class ScaleRatio(str, Enum):
    """Proportional relationship between parent and nested frame."""
    GOLDEN = "golden"          # ~0.618 — feels natural, classic
    DRAMATIC = "dramatic"      # ~0.3 — rapid size reduction, deep tunnel effect
    SUBTLE = "subtle"          # ~0.8 — barely smaller, uncanny doubling
    IRREGULAR = "irregular"    # Non-uniform scaling across levels
    EXPANDING = "expanding"    # Nested image is LARGER (inverted Droste)


class PortalGeometry(str, Enum):
    """Shape and type of the frame-within-frame boundary."""
    MIRROR = "mirror"          # Reflective surface — implies self-awareness
    SCREEN = "screen"          # TV/phone/monitor — media-within-media
    PACKAGE = "package"        # Product packaging (the original Droste pattern)
    WINDOW = "window"          # Architectural opening — spatial recursion
    PHOTOGRAPH = "photograph"  # Held/displayed photo — temporal recursion
    PAINTING = "painting"      # Art-within-art — meta-creative
    LIQUID = "liquid"          # Reflection in water/coffee/wine — organic portal
    CIRCULAR = "circular"      # Lens, magnifying glass, porthole
    IRREGULAR = "irregular"    # Torn edge, organic boundary, cloud shape
    ANAMORPHIC = "anamorphic"  # Distorted geometry requiring specific viewpoint


class PortalPlacement(str, Enum):
    """Where the recursive frame sits within the composition."""
    CENTER = "center"          # Symmetric, formal, hypnotic
    THIRDS = "thirds"          # Rule-of-thirds offset — dynamic
    HELD = "held"              # Character holds/presents the nested frame
    ENVIRONMENTAL = "environmental"  # Part of the scene architecture
    PERIPHERAL = "peripheral"  # Edge/corner — discovered, not announced
    OVERLAPPING = "overlapping"  # Portal bleeds across composition boundary


class ContentMutation(str, Enum):
    """How content transforms between recursion levels."""
    EXACT = "exact"            # Perfect replica (classic Droste)
    TEMPORAL = "temporal"      # Time shifts: season, time-of-day, era
    CHROMATIC = "chromatic"    # Color palette shifts per level
    STYLISTIC = "stylistic"   # Art style changes: photo→painting→sketch
    NARRATIVE = "narrative"    # Story progression across levels
    DEGRADED = "degraded"     # Fidelity loss: sharp→grainy→abstract
    ENHANCED = "enhanced"      # Each level GAINS detail/clarity (inverted decay)
    PERSPECTIVE = "perspective"  # Viewpoint rotates or shifts per level
    NONE_BREAK = "none_break"  # Final level shows something completely different


class TerminationStrategy(str, Enum):
    """How the deepest recursion level resolves."""
    VANISH = "vanish"          # Fades to point — infinite regression implied
    BLUR = "blur"              # Soft focus dissolution
    BLACK = "black"            # Hard stop — void at center
    REVEAL = "reveal"          # Deepest level shows hidden content (payoff)
    MIRROR_BREAK = "mirror_break"  # Recursion shatters at final level
    LOOP = "loop"              # Deepest level contains the outermost (true fixed-point)
    EMERGENCE = "emergence"    # Something new appears at the deepest level
    TEXT = "text"              # Resolves to typography/message (CTA in advertising)


class AdvertisingIntent(str, Enum):
    """The rhetorical function of the recursion in commercial context."""
    INFINITE_QUALITY = "infinite_quality"    # Product is endlessly good
    SELF_PERPETUATING = "self_perpetuating"  # Product creates its own demand
    UNBOXING = "unboxing"                    # Reveal/discovery narrative
    META_AWARENESS = "meta_awareness"        # Brand knows it's an ad (wink)
    HERITAGE = "heritage"                    # Timelessness through recursion
    CRAFT = "craft"                          # Attention to detail at every scale
    VIRAL = "viral"                          # Designed for share/screenshot loops
    NONE = "none"                            # Pure aesthetic, no commercial frame


# ============================================================
# LAYER 2: Compositional Mapping (zero-cost olog morphisms)
# ============================================================

# Geometric specifications derived from taxonomy selections
PORTAL_GEOMETRY_SPECS = {
    PortalGeometry.MIRROR: {
        "boundary": "reflective plane with slight convexity",
        "light_behavior": "specular reflection with environment mapping",
        "edge_treatment": "beveled frame or frameless with light caustics",
        "depth_cue": "reflected scene at equal depth behind surface plane"
    },
    PortalGeometry.SCREEN: {
        "boundary": "rectangular with rounded corners, 1-3px bezel",
        "light_behavior": "emissive surface, slight bloom at edges",
        "edge_treatment": "device frame with material texture (aluminum, plastic)",
        "depth_cue": "flat luminous plane, content appears behind glass"
    },
    PortalGeometry.PACKAGE: {
        "boundary": "product-shaped contour following label geometry",
        "light_behavior": "printed surface with ambient occlusion in folds",
        "edge_treatment": "label edge with slight lift/curl for realism",
        "depth_cue": "surface-mapped, no actual depth — recursion is graphic"
    },
    PortalGeometry.WINDOW: {
        "boundary": "architectural opening with sill, lintel, mullions",
        "light_behavior": "transmitted light with interior/exterior exposure split",
        "edge_treatment": "architectural material (stone, wood, steel frame)",
        "depth_cue": "true spatial depth — scene continues through opening"
    },
    PortalGeometry.PHOTOGRAPH: {
        "boundary": "rectangular with white border or flush-cut",
        "light_behavior": "matte/glossy print surface catching ambient light",
        "edge_treatment": "paper edge, possible curl or held by fingers",
        "depth_cue": "flat artifact held in 3D space, parallax with holder"
    },
    PortalGeometry.PAINTING: {
        "boundary": "canvas on stretcher bars or ornate frame",
        "light_behavior": "diffuse surface with impasto texture catching raking light",
        "edge_treatment": "gilded frame, raw canvas edge, or gallery-wrapped",
        "depth_cue": "painterly depth illusion within physical flat object"
    },
    PortalGeometry.LIQUID: {
        "boundary": "irregular meniscus or surface-tension contour",
        "light_behavior": "Fresnel reflection blending with refracted subsurface",
        "edge_treatment": "soft caustic edge, no hard boundary",
        "depth_cue": "reflection sits ON surface, creating half-depth ambiguity"
    },
    PortalGeometry.CIRCULAR: {
        "boundary": "perfect circle or slight ellipse from perspective",
        "light_behavior": "lens distortion with chromatic aberration at edges",
        "edge_treatment": "metal or glass rim, possible lens flare",
        "depth_cue": "magnified or focused — content appears closer than parent"
    },
    PortalGeometry.IRREGULAR: {
        "boundary": "organic contour — torn paper, cloud edge, foliage gap",
        "light_behavior": "ambient, matching parent scene lighting",
        "edge_treatment": "textured boundary with material-appropriate roughness",
        "depth_cue": "variable — boundary shape implies natural vs. artificial"
    },
    PortalGeometry.ANAMORPHIC: {
        "boundary": "distorted geometry resolving from single viewpoint",
        "light_behavior": "stretched across surfaces, coherent only from camera angle",
        "edge_treatment": "spans multiple surfaces (floor→wall, table→cup)",
        "depth_cue": "perspective-dependent — flattens or distorts when camera moves"
    },
}

SCALE_RATIO_VALUES = {
    ScaleRatio.GOLDEN: {"ratio": 0.618, "visual_feel": "organic, naturally balanced"},
    ScaleRatio.DRAMATIC: {"ratio": 0.3, "visual_feel": "tunnel-like, vertiginous depth"},
    ScaleRatio.SUBTLE: {"ratio": 0.8, "visual_feel": "uncanny near-doubling"},
    ScaleRatio.IRREGULAR: {"ratio": "variable", "visual_feel": "asymmetric, destabilized"},
    ScaleRatio.EXPANDING: {"ratio": 1.3, "visual_feel": "inverted — inner overwhelms outer"},
}

MUTATION_VECTORS = {
    ContentMutation.EXACT: {"per_level_delta": "none", "accumulates": False},
    ContentMutation.TEMPORAL: {"per_level_delta": "time_shift", "accumulates": True,
                               "examples": ["dawn→noon→dusk", "spring→summer→autumn", "1950s→1980s→2020s"]},
    ContentMutation.CHROMATIC: {"per_level_delta": "palette_rotation", "accumulates": True,
                                "examples": ["warm→cool", "saturated→muted", "complementary shift per level"]},
    ContentMutation.STYLISTIC: {"per_level_delta": "rendering_mode", "accumulates": True,
                                "examples": ["photograph→watercolor→pencil", "3D→flat→wireframe"]},
    ContentMutation.NARRATIVE: {"per_level_delta": "story_beat", "accumulates": True,
                                "examples": ["setup→conflict→resolution", "seed→bloom→fruit"]},
    ContentMutation.DEGRADED: {"per_level_delta": "fidelity_loss", "accumulates": True,
                               "examples": ["8K→VHS→static", "sharp→motion-blur→abstract"]},
    ContentMutation.ENHANCED: {"per_level_delta": "fidelity_gain", "accumulates": True,
                               "examples": ["sketch→detailed→hyperreal", "macro→micro→molecular"]},
    ContentMutation.PERSPECTIVE: {"per_level_delta": "viewpoint_rotation", "accumulates": True,
                                  "examples": ["front→3/4→profile", "eye-level→birds-eye→worms-eye"]},
    ContentMutation.NONE_BREAK: {"per_level_delta": "total_replacement_at_final", "accumulates": False},
}

TERMINATION_SPECS = {
    TerminationStrategy.VANISH: "innermost frame converges to vanishing point at image center",
    TerminationStrategy.BLUR: "gaussian blur radius increases 2x per level, final level is pure bokeh",
    TerminationStrategy.BLACK: "innermost frame contains solid black void, hard edge",
    TerminationStrategy.REVEAL: "innermost frame contains distinct subject not present in parent levels",
    TerminationStrategy.MIRROR_BREAK: "innermost portal shows cracked/shattered version of boundary material",
    TerminationStrategy.LOOP: "innermost frame contains exact copy of outermost composition (Möbius)",
    TerminationStrategy.EMERGENCE: "innermost frame contains subject that contextualizes all outer levels",
    TerminationStrategy.TEXT: "innermost frame resolves to typography — brand name, CTA, or message",
}


# ============================================================
# LAYER 3: Tool Interface (maps to LLM synthesis)
# ============================================================

class DrosteComposition(BaseModel):
    """Full Droste effect specification."""
    recursion_depth: RecursionDepth = Field(
        default=RecursionDepth.DOUBLE,
        description="Number of visible recursion levels"
    )
    scale_ratio: ScaleRatio = Field(
        default=ScaleRatio.GOLDEN,
        description="Size relationship between parent and nested frame"
    )
    portal_geometry: PortalGeometry = Field(
        default=PortalGeometry.PACKAGE,
        description="Shape/type of the recursive boundary"
    )
    portal_placement: PortalPlacement = Field(
        default=PortalPlacement.HELD,
        description="Where the portal sits in composition"
    )
    content_mutation: ContentMutation = Field(
        default=ContentMutation.EXACT,
        description="How content transforms between recursion levels"
    )
    termination: TerminationStrategy = Field(
        default=TerminationStrategy.VANISH,
        description="How the deepest level resolves"
    )
    advertising_intent: AdvertisingIntent = Field(
        default=AdvertisingIntent.NONE,
        description="Rhetorical function in commercial context"
    )
    subject_description: Optional[str] = Field(
        default=None,
        description="Brief description of the scene/subject being recursed"
    )
    mutation_detail: Optional[str] = Field(
        default=None,
        description="Specific mutation vector if content_mutation is not EXACT"
    )


@mcp.tool()
def get_droste_visual_types() -> dict:
    """List all Droste visual vocabulary axes with their enumerated values.
    
    Returns the complete taxonomy across all compositional dimensions,
    enabling deterministic parameter selection before creative synthesis.
    """
    return {
        "recursion_depth": {e.value: e.name for e in RecursionDepth},
        "scale_ratio": {e.value: {"name": e.name, **SCALE_RATIO_VALUES[e]} for e in ScaleRatio},
        "portal_geometry": {e.value: e.name for e in PortalGeometry},
        "portal_placement": {e.value: e.name for e in PortalPlacement},
        "content_mutation": {e.value: e.name for e in ContentMutation},
        "termination": {e.value: e.name for e in TerminationStrategy},
        "advertising_intent": {e.value: e.name for e in AdvertisingIntent},
    }


@mcp.tool()
def get_portal_geometry_specs(geometry: PortalGeometry) -> dict:
    """Get detailed geometric specifications for a portal type.
    
    Returns boundary shape, light behavior, edge treatment, and depth cue
    specifications ready for translation to image generation vocabulary.
    """
    return {
        "geometry": geometry.value,
        "specs": PORTAL_GEOMETRY_SPECS[geometry]
    }


@mcp.tool()
def get_mutation_vector(mutation: ContentMutation) -> dict:
    """Get the transformation vector for a content mutation type.
    
    Returns per-level delta, accumulation behavior, and concrete examples
    of how content changes across recursion levels.
    """
    return {
        "mutation": mutation.value,
        "vector": MUTATION_VECTORS[mutation]
    }


@mcp.tool()
def map_droste_parameters(
    recursion_depth: RecursionDepth = RecursionDepth.DOUBLE,
    scale_ratio: ScaleRatio = ScaleRatio.GOLDEN,
    portal_geometry: PortalGeometry = PortalGeometry.PACKAGE,
    portal_placement: PortalPlacement = PortalPlacement.HELD,
    content_mutation: ContentMutation = ContentMutation.EXACT,
    termination: TerminationStrategy = TerminationStrategy.VANISH,
    advertising_intent: AdvertisingIntent = AdvertisingIntent.NONE,
) -> dict:
    """Map a complete Droste configuration to compositional parameters.
    
    Combines all taxonomy selections into a unified parameter set with
    geometric specifications, mutation vectors, and structural metadata.
    This is the primary deterministic mapping tool — its output feeds
    directly into LLM synthesis for final prompt generation.
    
    Returns compositional parameters with explicit geometric specs,
    not suggestive descriptions.
    """
    portal_specs = PORTAL_GEOMETRY_SPECS[portal_geometry]
    scale_info = SCALE_RATIO_VALUES[scale_ratio]
    mutation_info = MUTATION_VECTORS[content_mutation]
    termination_spec = TERMINATION_SPECS[termination]

    # Compute structural tension indicators
    tension_factors = []
    if scale_ratio == ScaleRatio.EXPANDING:
        tension_factors.append("inverted_scale: inner overwhelms outer frame")
    if content_mutation == ContentMutation.NONE_BREAK:
        tension_factors.append("recursion_violation: final level breaks pattern")
    if termination == TerminationStrategy.MIRROR_BREAK:
        tension_factors.append("boundary_disruption: portal integrity fails")
    if portal_placement == PortalPlacement.OVERLAPPING:
        tension_factors.append("frame_bleed: portal crosses composition boundary")
    if recursion_depth == RecursionDepth.BROKEN:
        tension_factors.append("interrupted_recursion: self-similarity deliberately violated")

    return {
        "composition": {
            "recursion": {
                "depth": recursion_depth.value,
                "scale_per_level": scale_info["ratio"],
                "visual_feel": scale_info["visual_feel"],
            },
            "portal": {
                "geometry": portal_geometry.value,
                "boundary": portal_specs["boundary"],
                "light_behavior": portal_specs["light_behavior"],
                "edge_treatment": portal_specs["edge_treatment"],
                "depth_cue": portal_specs["depth_cue"],
                "placement": portal_placement.value,
            },
            "mutation": {
                "type": content_mutation.value,
                "per_level_delta": mutation_info["per_level_delta"],
                "accumulates": mutation_info["accumulates"],
                "examples": mutation_info.get("examples", []),
            },
            "termination": {
                "strategy": termination.value,
                "spec": termination_spec,
            },
            "intent": advertising_intent.value,
        },
        "structural_tension": tension_factors if tension_factors else ["none — stable recursive composition"],
        "fixed_point_type": "true" if termination == TerminationStrategy.LOOP else "approximate",
    }


@mcp.tool()
def generate_droste_prompt(
    recursion_depth: RecursionDepth = RecursionDepth.DOUBLE,
    scale_ratio: ScaleRatio = ScaleRatio.GOLDEN,
    portal_geometry: PortalGeometry = PortalGeometry.PACKAGE,
    portal_placement: PortalPlacement = PortalPlacement.HELD,
    content_mutation: ContentMutation = ContentMutation.EXACT,
    termination: TerminationStrategy = TerminationStrategy.VANISH,
    advertising_intent: AdvertisingIntent = AdvertisingIntent.NONE,
    subject_description: str = "",
    mutation_detail: str = "",
) -> dict:
    """Generate an image-generation-ready prompt from Droste parameters.
    
    Translates the complete parameter set into explicit geometric
    specifications suitable for text-to-image systems. Uses neutral
    compositional descriptions — structural tension indicators describe
    the configuration, they do not prescribe visual success or failure.
    
    The prompt uses explicit spatial language:
    - Precise angles and positions for portal placement
    - Specific scale ratios between recursion levels  
    - Material and light specifications for portal boundaries
    - Exact mutation deltas per recursion level
    """
    params = map_droste_parameters(
        recursion_depth, scale_ratio, portal_geometry,
        portal_placement, content_mutation, termination,
        advertising_intent
    )

    # Build geometric placement specification
    placement_specs = {
        PortalPlacement.CENTER: "portal centered at composition midpoint (50%, 50%), symmetric padding",
        PortalPlacement.THIRDS: "portal positioned at right-third intersection (66%, 38%), asymmetric negative space left",
        PortalPlacement.HELD: "portal held by subject's hands at chest height, 15° tilt toward viewer, creating reciprocal gaze vector between subject and nested self",
        PortalPlacement.ENVIRONMENTAL: "portal integrated into scene architecture, flush with environmental surface plane",
        PortalPlacement.PERIPHERAL: "portal at lower-right (78%, 72%), partially cropped by frame edge, discovered not announced",
        PortalPlacement.OVERLAPPING: "portal extends 15% beyond composition boundary on one edge, breaking containment",
    }

    # Build depth-specific recursion description
    depth_descriptions = {
        RecursionDepth.SINGLE: "one nested frame visible within parent composition",
        RecursionDepth.DOUBLE: "two recursion levels: parent contains nested frame, which contains second nested frame",
        RecursionDepth.TRIPLE: "three recursion levels with progressive scale reduction per level",
        RecursionDepth.INFINITE: f"recursion continues to vanishing point, each level at {params['composition']['recursion']['scale_per_level']}x scale of parent",
        RecursionDepth.BROKEN: "recursion proceeds for 2-3 levels then deliberately stops — final nested frame contains non-recursive content",
    }

    prompt_components = {
        "subject": subject_description or "[subject not specified — provide scene description]",
        "recursion": depth_descriptions[recursion_depth],
        "scale": f"each nested level at {params['composition']['recursion']['scale_per_level']}x scale of parent — {params['composition']['recursion']['visual_feel']}",
        "portal": f"{portal_geometry.value} portal: {params['composition']['portal']['boundary']}. Light: {params['composition']['portal']['light_behavior']}. Edge: {params['composition']['portal']['edge_treatment']}",
        "placement": placement_specs[portal_placement],
        "mutation": f"{content_mutation.value}: {params['composition']['mutation']['per_level_delta']}" + (f" — {mutation_detail}" if mutation_detail else ""),
        "termination": params["composition"]["termination"]["spec"],
        "structural_tension": params["structural_tension"],
    }

    return {
        "prompt_components": prompt_components,
        "full_parameters": params,
        "synthesis_ready": True,
        "note": "Components use explicit geometric specifications. Combine into final prompt via LLM creative synthesis layer."
    }


@mcp.tool()
def search_droste_patterns(
    query: str,
) -> dict:
    """Search for Droste configurations matching a descriptive query.
    
    Maps natural language descriptions to taxonomy selections.
    Examples:
      'product packaging that shows itself' → package portal, exact mutation, infinite depth
      'phone screen showing the same scene' → screen portal, exact mutation
      'painting within a painting aging over time' → painting portal, temporal mutation
      'coffee cup reflection' → liquid portal, chromatic mutation
    """
    # Keyword → taxonomy mapping (deterministic extraction)
    query_lower = query.lower()

    # Portal geometry detection
    portal_keywords = {
        "mirror": PortalGeometry.MIRROR, "reflect": PortalGeometry.MIRROR,
        "screen": PortalGeometry.SCREEN, "phone": PortalGeometry.SCREEN,
        "monitor": PortalGeometry.SCREEN, "tv": PortalGeometry.SCREEN,
        "tablet": PortalGeometry.SCREEN, "laptop": PortalGeometry.SCREEN,
        "package": PortalGeometry.PACKAGE, "box": PortalGeometry.PACKAGE,
        "label": PortalGeometry.PACKAGE, "can": PortalGeometry.PACKAGE,
        "bottle": PortalGeometry.PACKAGE,
        "window": PortalGeometry.WINDOW, "door": PortalGeometry.WINDOW,
        "arch": PortalGeometry.WINDOW,
        "photo": PortalGeometry.PHOTOGRAPH, "polaroid": PortalGeometry.PHOTOGRAPH,
        "picture": PortalGeometry.PHOTOGRAPH, "snapshot": PortalGeometry.PHOTOGRAPH,
        "painting": PortalGeometry.PAINTING, "canvas": PortalGeometry.PAINTING,
        "portrait": PortalGeometry.PAINTING, "mural": PortalGeometry.PAINTING,
        "coffee": PortalGeometry.LIQUID, "water": PortalGeometry.LIQUID,
        "wine": PortalGeometry.LIQUID, "puddle": PortalGeometry.LIQUID,
        "lens": PortalGeometry.CIRCULAR, "magnif": PortalGeometry.CIRCULAR,
        "porthole": PortalGeometry.CIRCULAR, "scope": PortalGeometry.CIRCULAR,
        "torn": PortalGeometry.IRREGULAR, "cloud": PortalGeometry.IRREGULAR,
        "organic": PortalGeometry.IRREGULAR,
        "anamorphic": PortalGeometry.ANAMORPHIC, "distort": PortalGeometry.ANAMORPHIC,
    }

    # Mutation detection
    mutation_keywords = {
        "age": ContentMutation.TEMPORAL, "season": ContentMutation.TEMPORAL,
        "time": ContentMutation.TEMPORAL, "era": ContentMutation.TEMPORAL,
        "history": ContentMutation.TEMPORAL, "evolv": ContentMutation.TEMPORAL,
        "color": ContentMutation.CHROMATIC, "palette": ContentMutation.CHROMATIC,
        "hue": ContentMutation.CHROMATIC, "tint": ContentMutation.CHROMATIC,
        "style": ContentMutation.STYLISTIC, "sketch": ContentMutation.STYLISTIC,
        "watercolor": ContentMutation.STYLISTIC, "abstract": ContentMutation.STYLISTIC,
        "story": ContentMutation.NARRATIVE, "progress": ContentMutation.NARRATIVE,
        "journey": ContentMutation.NARRATIVE, "grow": ContentMutation.NARRATIVE,
        "decay": ContentMutation.DEGRADED, "degrad": ContentMutation.DEGRADED,
        "glitch": ContentMutation.DEGRADED, "corrupt": ContentMutation.DEGRADED,
        "enhance": ContentMutation.ENHANCED, "detail": ContentMutation.ENHANCED,
        "zoom": ContentMutation.ENHANCED, "macro": ContentMutation.ENHANCED,
        "angle": ContentMutation.PERSPECTIVE, "rotate": ContentMutation.PERSPECTIVE,
        "view": ContentMutation.PERSPECTIVE,
        "break": ContentMutation.NONE_BREAK, "surprise": ContentMutation.NONE_BREAK,
        "reveal": ContentMutation.NONE_BREAK, "twist": ContentMutation.NONE_BREAK,
    }

    detected_portal = None
    detected_mutation = None

    for keyword, portal in portal_keywords.items():
        if keyword in query_lower:
            detected_portal = portal
            break

    for keyword, mutation in mutation_keywords.items():
        if keyword in query_lower:
            detected_mutation = mutation
            break

    # Default to classic Droste if no mutation detected
    if detected_mutation is None:
        detected_mutation = ContentMutation.EXACT

    # Default to package if no portal detected
    if detected_portal is None:
        detected_portal = PortalGeometry.PACKAGE

    suggested_config = {
        "portal_geometry": detected_portal.value,
        "content_mutation": detected_mutation.value,
        "portal_specs": PORTAL_GEOMETRY_SPECS[detected_portal],
        "mutation_vector": MUTATION_VECTORS[detected_mutation],
        "suggested_complements": {
            "recursion_depth": RecursionDepth.INFINITE.value if detected_mutation == ContentMutation.EXACT else RecursionDepth.TRIPLE.value,
            "scale_ratio": ScaleRatio.GOLDEN.value,
            "termination": TerminationStrategy.VANISH.value if detected_mutation == ContentMutation.EXACT else TerminationStrategy.REVEAL.value,
        }
    }

    return {
        "query": query,
        "detected_parameters": suggested_config,
        "confidence": "high" if detected_portal != PortalGeometry.PACKAGE or detected_mutation != ContentMutation.EXACT else "default_fallback",
    }


@mcp.tool()
def get_droste_composition_analysis(
    portal_geometry: PortalGeometry,
    portal_placement: PortalPlacement,
    content_mutation: ContentMutation,
    recursion_depth: RecursionDepth,
) -> dict:
    """Analyze structural properties of a Droste configuration.
    
    Returns categorical properties: whether the composition forms a 
    true fixed-point, the degree of self-similarity, gaze/vector 
    dynamics, and compositional weight distribution.
    
    Structural tension is reported neutrally — it indicates 
    configuration properties, not quality judgments.
    """
    # Fixed-point analysis
    is_true_fixed_point = (content_mutation == ContentMutation.EXACT)
    is_approximate_fixed_point = content_mutation in [
        ContentMutation.CHROMATIC, ContentMutation.DEGRADED
    ]

    # Self-similarity metric
    similarity_by_mutation = {
        ContentMutation.EXACT: 1.0,
        ContentMutation.CHROMATIC: 0.85,
        ContentMutation.PERSPECTIVE: 0.7,
        ContentMutation.DEGRADED: 0.6,
        ContentMutation.ENHANCED: 0.6,
        ContentMutation.STYLISTIC: 0.4,
        ContentMutation.TEMPORAL: 0.3,
        ContentMutation.NARRATIVE: 0.2,
        ContentMutation.NONE_BREAK: 0.0,
    }

    # Gaze vector analysis for held portals
    gaze_dynamics = None
    if portal_placement == PortalPlacement.HELD:
        gaze_dynamics = {
            "primary_vector": "subject's gaze directed at viewer",
            "secondary_vector": "nested subject's gaze creates recursive eye contact",
            "reciprocal": True,
            "spec": "each nested figure's gaze at 0° (direct) to viewer, creating infinite eye-contact tunnel"
        }
    elif portal_placement == PortalPlacement.CENTER:
        gaze_dynamics = {
            "primary_vector": "viewer drawn to center by symmetric framing",
            "secondary_vector": "centripetal visual pull toward vanishing point",
            "reciprocal": False,
            "spec": "radial symmetry creates inward spiral, gaze converges to center"
        }

    # Compositional weight
    weight_distribution = {
        PortalPlacement.CENTER: "symmetric — equal weight all quadrants",
        PortalPlacement.THIRDS: "dynamic balance — visual weight offset right/upper",
        PortalPlacement.HELD: "figure-ground — subject anchors composition, portal creates depth",
        PortalPlacement.ENVIRONMENTAL: "integrated — portal weight distributed across scene",
        PortalPlacement.PERIPHERAL: "asymmetric — primary composition dominates, portal is accent",
        PortalPlacement.OVERLAPPING: "destabilized — broken containment shifts weight to portal edge",
    }

    return {
        "fixed_point": {
            "is_true": is_true_fixed_point,
            "is_approximate": is_approximate_fixed_point,
            "self_similarity": similarity_by_mutation.get(content_mutation, 0.5),
        },
        "gaze_dynamics": gaze_dynamics,
        "weight_distribution": weight_distribution[portal_placement],
        "depth_perception": {
            "levels": recursion_depth.value,
            "creates_tunnel": recursion_depth in [RecursionDepth.INFINITE, RecursionDepth.TRIPLE],
            "portal_as_window": portal_geometry in [PortalGeometry.WINDOW, PortalGeometry.MIRROR, PortalGeometry.CIRCULAR],
        },
        "endofunctor_classification": "identity" if is_true_fixed_point else "contractive" if is_approximate_fixed_point else "transformative",
    }


# ============================================================
# PHASE 2.6: Rhythmic Composition (Forced-Orbit Oscillations)
# ============================================================
#
# 5D Morphospace for Droste Effects
# ----------------------------------
# Maps the categorical taxonomies above onto a continuous parameter
# space suitable for trajectory computation, attractor discovery,
# and cross-domain composition via Tier 4D.
#
# Parameters:
#   recursion_intensity  - Depth of self-reference
#                          0.0 = single nested frame
#                          1.0 = infinite vanishing-point regression
#   scale_compression    - How rapidly nested frames shrink
#                          0.0 = subtle (ratio ~0.8, near-doubling)
#                          1.0 = dramatic (ratio ~0.3, deep tunnel)
#   portal_organicity    - Boundary character
#                          0.0 = precise geometric (screen, mirror)
#                          1.0 = organic/fluid (liquid, irregular, torn)
#   mutation_magnitude   - Content transformation between levels
#                          0.0 = exact replica (classic Droste)
#                          1.0 = complete metamorphosis (narrative/break)
#   termination_revelation - What the deepest level offers
#                          0.0 = dissolution (vanish, blur, void)
#                          1.0 = revelation (emerge, reveal, loop)

DROSTE_PARAMETER_NAMES = [
    "recursion_intensity",
    "scale_compression",
    "portal_organicity",
    "mutation_magnitude",
    "termination_revelation",
]

CANONICAL_STATES: Dict[str, Dict[str, float]] = {
    "classic_droste": {
        # The original cocoa tin: infinite recursion, golden ratio, exact copy, vanish
        "recursion_intensity": 1.0,
        "scale_compression": 0.45,
        "portal_organicity": 0.15,
        "mutation_magnitude": 0.0,
        "termination_revelation": 0.0,
    },
    "mise_en_abyme": {
        # Art-within-art: painting portal, stylistic mutation, moderate depth
        "recursion_intensity": 0.65,
        "scale_compression": 0.50,
        "portal_organicity": 0.40,
        "mutation_magnitude": 0.70,
        "termination_revelation": 0.55,
    },
    "digital_regression": {
        # Screen recursion: device frames, chromatic shift, double depth
        "recursion_intensity": 0.40,
        "scale_compression": 0.55,
        "portal_organicity": 0.05,
        "mutation_magnitude": 0.35,
        "termination_revelation": 0.20,
    },
    "organic_reflection": {
        # Liquid/natural portal: soft boundaries, degraded fidelity
        "recursion_intensity": 0.30,
        "scale_compression": 0.20,
        "portal_organicity": 0.90,
        "mutation_magnitude": 0.45,
        "termination_revelation": 0.15,
    },
    "infinite_tunnel": {
        # Pure geometric tunnel: maximum depth, dramatic scale, precise circular portal
        "recursion_intensity": 1.0,
        "scale_compression": 0.95,
        "portal_organicity": 0.10,
        "mutation_magnitude": 0.0,
        "termination_revelation": 0.0,
    },
    "metamorphic_reveal": {
        # Transformation narrative: progressive mutation, emergence at deepest level
        "recursion_intensity": 0.60,
        "scale_compression": 0.40,
        "portal_organicity": 0.50,
        "mutation_magnitude": 0.95,
        "termination_revelation": 1.0,
    },
    "broken_frame": {
        # Deliberate disruption: recursion interrupted, inverted scale, surprise reveal
        "recursion_intensity": 0.20,
        "scale_compression": 0.10,
        "portal_organicity": 0.75,
        "mutation_magnitude": 0.85,
        "termination_revelation": 0.80,
    },
}


# Phase 2.6 Rhythmic Presets
# --------------------------
# Each preset oscillates between two canonical states using a specific
# waveform pattern. Forced-orbit integration guarantees perfect periodic
# closure with zero numerical drift.

DROSTE_RHYTHMIC_PRESETS: Dict[str, dict] = {
    "depth_breathing": {
        "description": "Recursion intensity oscillates between surface reflection and infinite regression",
        "state_a": "organic_reflection",
        "state_b": "classic_droste",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 20,
    },
    "portal_metamorphosis": {
        "description": "Portal character shifts between precise digital frames and painterly art-within-art",
        "state_a": "digital_regression",
        "state_b": "mise_en_abyme",
        "pattern": "sinusoidal",
        "num_cycles": 3,
        "steps_per_cycle": 24,
    },
    "mutation_wave": {
        "description": "Content fidelity sweeps from perfect replica through full metamorphosis and back",
        "state_a": "classic_droste",
        "state_b": "metamorphic_reveal",
        "pattern": "triangular",
        "num_cycles": 4,
        "steps_per_cycle": 18,
    },
    "scale_pulse": {
        "description": "Scale compression pulses between subtle near-doubling and dramatic tunnel depth",
        "state_a": "organic_reflection",
        "state_b": "infinite_tunnel",
        "pattern": "sinusoidal",
        "num_cycles": 5,
        "steps_per_cycle": 16,
    },
    "frame_disruption": {
        "description": "Abrupt toggle between stable art-recursion and deliberately broken framing",
        "state_a": "mise_en_abyme",
        "state_b": "broken_frame",
        "pattern": "square",
        "num_cycles": 5,
        "steps_per_cycle": 14,
    },
}


def _generate_droste_oscillation(
    num_steps: int,
    num_cycles: float,
    pattern: str,
) -> np.ndarray:
    """Generate oscillation waveform in [0, 1].

    Uses rational phase arithmetic for square/triangular waves to avoid
    floating-point boundary errors at cycle endpoints.

    Args:
        num_steps: Total number of trajectory steps.
        num_cycles: Number of complete oscillation cycles.
        pattern: One of 'sinusoidal', 'triangular', 'square'.

    Returns:
        1-D array of shape (num_steps,) with values in [0, 1].
    """
    if pattern == "sinusoidal":
        t = np.linspace(0, 2 * np.pi * num_cycles, num_steps, endpoint=False)
        return 0.5 * (1.0 + np.sin(t))
    elif pattern == "triangular":
        alpha = np.empty(num_steps)
        for i in range(num_steps):
            phase = (num_cycles * i / num_steps) % 1.0
            alpha[i] = 2.0 * phase if phase < 0.5 else 2.0 * (1.0 - phase)
        return alpha
    elif pattern == "square":
        alpha = np.empty(num_steps)
        for i in range(num_steps):
            phase = (num_cycles * i / num_steps) % 1.0
            alpha[i] = 0.0 if phase < 0.5 else 1.0
        return alpha
    else:
        raise ValueError(f"Unknown oscillation pattern: {pattern}")


def _compute_droste_preset_trajectory(preset_name: str) -> dict:
    """Compute full trajectory for a Phase 2.6 rhythmic preset.

    Returns dict with 'steps' (list of state dicts), 'period',
    'total_steps', 'closure_drift', and preset metadata.
    """
    if preset_name not in DROSTE_RHYTHMIC_PRESETS:
        return {"error": f"Unknown preset: {preset_name}",
                "available": list(DROSTE_RHYTHMIC_PRESETS.keys())}

    preset = DROSTE_RHYTHMIC_PRESETS[preset_name]
    state_a_id = preset["state_a"]
    state_b_id = preset["state_b"]

    if state_a_id not in CANONICAL_STATES:
        return {"error": f"Unknown canonical state: {state_a_id}"}
    if state_b_id not in CANONICAL_STATES:
        return {"error": f"Unknown canonical state: {state_b_id}"}

    vec_a = np.array([CANONICAL_STATES[state_a_id][p] for p in DROSTE_PARAMETER_NAMES])
    vec_b = np.array([CANONICAL_STATES[state_b_id][p] for p in DROSTE_PARAMETER_NAMES])

    num_cycles = preset["num_cycles"]
    steps_per_cycle = preset["steps_per_cycle"]
    total_steps = num_cycles * steps_per_cycle

    alpha = _generate_droste_oscillation(total_steps, num_cycles, preset["pattern"])

    trajectory = np.outer(1.0 - alpha, vec_a) + np.outer(alpha, vec_b)

    # Closure drift: max distance between corresponding steps across cycles
    # (should be ~0 for perfect periodic closure)
    max_cycle_drift = 0.0
    for i in range(total_steps - steps_per_cycle):
        drift = float(np.linalg.norm(trajectory[i] - trajectory[i + steps_per_cycle]))
        max_cycle_drift = max(max_cycle_drift, drift)

    steps = []
    for i in range(total_steps):
        state = {p: round(float(trajectory[i, j]), 6) for j, p in enumerate(DROSTE_PARAMETER_NAMES)}
        steps.append(state)

    return {
        "preset_name": preset_name,
        "description": preset["description"],
        "state_a": state_a_id,
        "state_b": state_b_id,
        "pattern": preset["pattern"],
        "num_cycles": num_cycles,
        "steps_per_cycle": steps_per_cycle,
        "period": steps_per_cycle,
        "total_steps": total_steps,
        "closure_drift": round(max_cycle_drift, 10),
        "bounds_check": {
            "min": {p: round(float(trajectory[:, j].min()), 6) for j, p in enumerate(DROSTE_PARAMETER_NAMES)},
            "max": {p: round(float(trajectory[:, j].max()), 6) for j, p in enumerate(DROSTE_PARAMETER_NAMES)},
            "all_in_bounds": bool(np.all(trajectory >= 0.0) and np.all(trajectory <= 1.0)),
        },
        "steps": steps,
    }


# ============================================================
# PHASE 2.7: Attractor Visualization Prompt Generation
# ============================================================
#
# Visual Types define the vocabulary for translating morphospace
# coordinates into image-generation-ready prompt fragments.
# Nearest-neighbor matching maps any 5D coordinate to the closest
# visual type, then returns weighted keywords.

DROSTE_VISUAL_TYPES: Dict[str, dict] = {
    "classic_cocoa_tin": {
        "coords": {
            "recursion_intensity": 1.0,
            "scale_compression": 0.45,
            "portal_organicity": 0.15,
            "mutation_magnitude": 0.0,
            "termination_revelation": 0.0,
        },
        "keywords": [
            "infinite self-similar recursion",
            "product packaging containing its own image",
            "golden-ratio nested frames converging to vanishing point",
            "precise rectangular label boundaries",
            "warm sepia tones with Dutch still-life lighting",
            "endlessly repeating identical scene",
            "hypnotic centripetal depth",
        ],
    },
    "screen_within_screen": {
        "coords": {
            "recursion_intensity": 0.40,
            "scale_compression": 0.55,
            "portal_organicity": 0.05,
            "mutation_magnitude": 0.35,
            "termination_revelation": 0.20,
        },
        "keywords": [
            "device screen displaying its own interface",
            "emissive LCD glow with edge bloom",
            "aluminum bezel frames at precise right angles",
            "slight chromatic shift between recursion levels",
            "flat luminous plane behind glass surface",
            "digital mise-en-abyme with pixel-perfect geometry",
            "cool blue-white screen light against ambient warmth",
        ],
    },
    "painterly_regression": {
        "coords": {
            "recursion_intensity": 0.65,
            "scale_compression": 0.50,
            "portal_organicity": 0.40,
            "mutation_magnitude": 0.70,
            "termination_revelation": 0.55,
        },
        "keywords": [
            "painting-within-painting with shifting art styles",
            "gilded ornate frame containing canvas on stretcher bars",
            "impasto texture catching raking gallery light",
            "stylistic metamorphosis across recursion levels",
            "oil-painting warmth transitioning to watercolor transparency",
            "art-historical depth and self-referential composition",
            "museum-quality framing with visible brushwork",
        ],
    },
    "liquid_reflection": {
        "coords": {
            "recursion_intensity": 0.30,
            "scale_compression": 0.20,
            "portal_organicity": 0.90,
            "mutation_magnitude": 0.45,
            "termination_revelation": 0.15,
        },
        "keywords": [
            "reflection in still water surface with meniscus boundary",
            "Fresnel reflections blending with refracted subsurface",
            "soft caustic edges dissolving frame boundaries",
            "organic portal with surface-tension contour",
            "subtle fidelity degradation in reflected image",
            "half-depth ambiguity between surface and depths",
            "muted color palette with diffused ambient light",
        ],
    },
    "geometric_tunnel": {
        "coords": {
            "recursion_intensity": 1.0,
            "scale_compression": 0.95,
            "portal_organicity": 0.10,
            "mutation_magnitude": 0.0,
            "termination_revelation": 0.0,
        },
        "keywords": [
            "dramatically compressed recursive tunnel to vanishing point",
            "rapid scale reduction creating vertiginous depth",
            "precise circular or lens-shaped portal boundaries",
            "exact self-similar replication at each level",
            "chromatic aberration at portal rim edges",
            "infinite corridor with forced perspective",
            "mathematical precision in nested geometric frames",
        ],
    },
    "narrative_emergence": {
        "coords": {
            "recursion_intensity": 0.60,
            "scale_compression": 0.40,
            "portal_organicity": 0.50,
            "mutation_magnitude": 0.95,
            "termination_revelation": 1.0,
        },
        "keywords": [
            "progressive transformation across recursion levels",
            "each nested frame advances a visual narrative",
            "innermost level reveals unexpected emergent content",
            "metamorphic content shifting form at each scale",
            "story arc from outer context to inner revelation",
            "mixed portal materials reflecting transformation theme",
            "dramatic payoff at deepest recursion level",
        ],
    },
    "shattered_recursion": {
        "coords": {
            "recursion_intensity": 0.20,
            "scale_compression": 0.10,
            "portal_organicity": 0.75,
            "mutation_magnitude": 0.85,
            "termination_revelation": 0.80,
        },
        "keywords": [
            "deliberately broken recursive pattern",
            "inverted scale where inner overwhelms outer",
            "torn organic boundary with material-edge roughness",
            "recursion violation at final level",
            "surprise content disrupting self-similar expectation",
            "irregular portal crossing composition boundary",
            "destabilized frame hierarchy with asymmetric weight",
        ],
    },
}


def _extract_droste_visual_vocabulary(
    state: Dict[str, float],
    strength: float = 1.0,
) -> dict:
    """Map a 5D Droste coordinate to nearest visual type and keywords.

    Uses Euclidean nearest-neighbor matching across DROSTE_VISUAL_TYPES.

    Args:
        state: Dict mapping parameter names to [0, 1] values.
        strength: Weight multiplier for keyword relevance (0.0–1.0).

    Returns:
        Dict with nearest_type, distance, keywords, strength.
    """
    point = np.array([state.get(p, 0.5) for p in DROSTE_PARAMETER_NAMES])

    best_dist = float("inf")
    best_type = None

    for vtype, vdata in DROSTE_VISUAL_TYPES.items():
        ref = np.array([vdata["coords"][p] for p in DROSTE_PARAMETER_NAMES])
        dist = float(np.linalg.norm(point - ref))
        if dist < best_dist:
            best_dist = dist
            best_type = vtype

    keywords = DROSTE_VISUAL_TYPES[best_type]["keywords"]
    if strength < 1.0:
        # Reduce keyword count proportionally
        n_kw = max(2, int(len(keywords) * strength))
        keywords = keywords[:n_kw]

    return {
        "nearest_type": best_type,
        "distance": round(best_dist, 6),
        "keywords": keywords,
        "strength": round(strength, 3),
    }


def _generate_droste_attractor_prompt(
    state: Dict[str, float],
    mode: str = "composite",
    strength: float = 1.0,
) -> dict:
    """Generate image-generation-ready prompt from morphospace coordinates.

    Args:
        state: Dict mapping parameter names to [0, 1] values.
        mode: 'composite' for blended prompt, 'keywords' for raw list.
        strength: Weight multiplier for keyword relevance.

    Returns:
        Dict with prompt string, vocabulary details, and coordinates.
    """
    vocab = _extract_droste_visual_vocabulary(state, strength)

    if mode == "keywords":
        return {
            "mode": "keywords",
            "visual_type": vocab["nearest_type"],
            "distance": vocab["distance"],
            "keywords": vocab["keywords"],
            "coordinates": {p: round(state.get(p, 0.5), 4) for p in DROSTE_PARAMETER_NAMES},
        }

    # Composite mode: build a coherent prompt fragment
    keyword_str = ", ".join(vocab["keywords"])
    prompt = f"Droste effect composition: {keyword_str}"

    return {
        "mode": "composite",
        "prompt": prompt,
        "visual_type": vocab["nearest_type"],
        "distance": vocab["distance"],
        "keyword_count": len(vocab["keywords"]),
        "coordinates": {p: round(state.get(p, 0.5), 4) for p in DROSTE_PARAMETER_NAMES},
    }


# ============================================================
# PHASE 2.6 / 2.7 TOOL INTERFACE
# ============================================================

@mcp.tool()
def get_droste_coordinates(state_name: str) -> dict:
    """Get normalized 5D morphospace coordinates for a canonical Droste state.

    Returns the parameter vector for a named state from the Droste
    morphospace. These coordinates enable trajectory computation,
    cross-domain composition, and attractor visualization.

    Available states: classic_droste, mise_en_abyme, digital_regression,
    organic_reflection, infinite_tunnel, metamorphic_reveal, broken_frame.
    """
    if state_name not in CANONICAL_STATES:
        return {
            "error": f"Unknown state: {state_name}",
            "available_states": list(CANONICAL_STATES.keys()),
        }
    coords = CANONICAL_STATES[state_name]
    return {
        "state": state_name,
        "parameter_names": DROSTE_PARAMETER_NAMES,
        "coordinates": coords,
    }


@mcp.tool()
def get_droste_morphospace_visual_types() -> dict:
    """List all Droste morphospace visual types with coordinates and keywords.

    Each visual type defines a recognizable Droste aesthetic in the 5D
    parameter space. Used for nearest-neighbor vocabulary matching when
    generating attractor visualization prompts.

    Distinct from get_droste_visual_types which returns the Layer 1
    categorical taxonomy axes.
    """
    types_summary = {}
    for vtype, vdata in DROSTE_VISUAL_TYPES.items():
        types_summary[vtype] = {
            "coordinates": vdata["coords"],
            "keywords": vdata["keywords"],
            "keyword_count": len(vdata["keywords"]),
        }
    return {
        "parameter_names": DROSTE_PARAMETER_NAMES,
        "visual_types": types_summary,
        "total_types": len(DROSTE_VISUAL_TYPES),
    }


@mcp.tool()
def list_droste_presets() -> dict:
    """List all canonical states available in the Droste morphospace.

    Returns coordinates for all named states used as preset endpoints.
    These states span the morphospace from classic infinite recursion
    through digital, organic, metamorphic, and disrupted configurations.
    """
    states = {}
    for name, coords in CANONICAL_STATES.items():
        states[name] = coords
    return {
        "parameter_names": DROSTE_PARAMETER_NAMES,
        "canonical_states": states,
        "total_states": len(CANONICAL_STATES),
    }


@mcp.tool()
def list_droste_rhythmic_presets() -> dict:
    """List all Phase 2.6 rhythmic presets with their oscillation parameters.

    Each preset defines a forced-orbit oscillation between two canonical
    states. Guaranteed periodic closure with zero numerical drift.

    Periods: depth_breathing=20, portal_metamorphosis=24, mutation_wave=18,
    scale_pulse=16, frame_disruption=14.
    """
    presets_summary = {}
    for name, preset in DROSTE_RHYTHMIC_PRESETS.items():
        presets_summary[name] = {
            "description": preset["description"],
            "state_a": preset["state_a"],
            "state_b": preset["state_b"],
            "pattern": preset["pattern"],
            "num_cycles": preset["num_cycles"],
            "steps_per_cycle": preset["steps_per_cycle"],
            "period": preset["steps_per_cycle"],
            "total_steps": preset["num_cycles"] * preset["steps_per_cycle"],
        }
    return {
        "presets": presets_summary,
        "total_presets": len(DROSTE_RHYTHMIC_PRESETS),
        "available_periods": sorted(set(
            p["steps_per_cycle"] for p in DROSTE_RHYTHMIC_PRESETS.values()
        )),
    }


@mcp.tool()
def apply_droste_preset(preset_name: str) -> dict:
    """Apply a Phase 2.6 rhythmic preset and generate the full oscillation trajectory.

    Computes the complete trajectory between two canonical states using the
    preset's waveform pattern. Returns all trajectory steps with coordinates,
    period, closure drift (should be ~0), and bounds validation.

    Available presets: depth_breathing, portal_metamorphosis, mutation_wave,
    scale_pulse, frame_disruption.
    """
    return _compute_droste_preset_trajectory(preset_name)


@mcp.tool()
def compute_droste_trajectory(
    state_a: str,
    state_b: str,
    pattern: str = "sinusoidal",
    num_cycles: int = 3,
    steps_per_cycle: int = 20,
) -> dict:
    """Compute smooth interpolation trajectory between two canonical states.

    Creates a custom oscillation between any two named states without using
    a predefined preset. Supports sinusoidal, triangular, and square
    waveform patterns.

    Args:
        state_a: Starting canonical state name.
        state_b: Ending canonical state name.
        pattern: Oscillation waveform ('sinusoidal', 'triangular', 'square').
        num_cycles: Number of complete oscillation cycles (1–10).
        steps_per_cycle: Steps per cycle (8–60).
    """
    if state_a not in CANONICAL_STATES:
        return {"error": f"Unknown state_a: {state_a}", "available": list(CANONICAL_STATES.keys())}
    if state_b not in CANONICAL_STATES:
        return {"error": f"Unknown state_b: {state_b}", "available": list(CANONICAL_STATES.keys())}
    if pattern not in ("sinusoidal", "triangular", "square"):
        return {"error": f"Unknown pattern: {pattern}", "available": ["sinusoidal", "triangular", "square"]}

    num_cycles = max(1, min(10, num_cycles))
    steps_per_cycle = max(8, min(60, steps_per_cycle))

    vec_a = np.array([CANONICAL_STATES[state_a][p] for p in DROSTE_PARAMETER_NAMES])
    vec_b = np.array([CANONICAL_STATES[state_b][p] for p in DROSTE_PARAMETER_NAMES])
    total_steps = num_cycles * steps_per_cycle

    alpha = _generate_droste_oscillation(total_steps, num_cycles, pattern)
    trajectory = np.outer(1.0 - alpha, vec_a) + np.outer(alpha, vec_b)

    closure_drift = 0.0
    for i in range(total_steps - steps_per_cycle):
        d = float(np.linalg.norm(trajectory[i] - trajectory[i + steps_per_cycle]))
        closure_drift = max(closure_drift, d)

    steps = []
    for i in range(total_steps):
        state = {p: round(float(trajectory[i, j]), 6) for j, p in enumerate(DROSTE_PARAMETER_NAMES)}
        steps.append(state)

    return {
        "state_a": state_a,
        "state_b": state_b,
        "pattern": pattern,
        "num_cycles": num_cycles,
        "steps_per_cycle": steps_per_cycle,
        "period": steps_per_cycle,
        "total_steps": total_steps,
        "closure_drift": round(closure_drift, 10),
        "bounds_check": {
            "min": {p: round(float(trajectory[:, j].min()), 6) for j, p in enumerate(DROSTE_PARAMETER_NAMES)},
            "max": {p: round(float(trajectory[:, j].max()), 6) for j, p in enumerate(DROSTE_PARAMETER_NAMES)},
            "all_in_bounds": bool(np.all(trajectory >= 0.0) and np.all(trajectory <= 1.0)),
        },
        "steps": steps,
    }


@mcp.tool()
def generate_droste_attractor_prompt(
    recursion_intensity: float = 0.5,
    scale_compression: float = 0.5,
    portal_organicity: float = 0.5,
    mutation_magnitude: float = 0.5,
    termination_revelation: float = 0.5,
    mode: str = "composite",
    strength: float = 1.0,
) -> dict:
    """Generate image-generation-ready prompt from 5D Droste morphospace coordinates.

    Maps arbitrary coordinates to the nearest visual type in the Droste
    vocabulary, then returns weighted keywords suitable for text-to-image
    systems (ComfyUI, Stable Diffusion, DALL-E, Midjourney).

    Args:
        recursion_intensity: Depth of self-reference (0.0=single, 1.0=infinite).
        scale_compression: Frame shrinkage rate (0.0=subtle, 1.0=dramatic tunnel).
        portal_organicity: Boundary character (0.0=geometric, 1.0=organic/fluid).
        mutation_magnitude: Content transformation (0.0=exact copy, 1.0=metamorphosis).
        termination_revelation: Deepest level (0.0=dissolve/void, 1.0=reveal/emerge).
        mode: 'composite' for blended prompt string, 'keywords' for raw list.
        strength: Keyword relevance weight (0.0–1.0).
    """
    state = {
        "recursion_intensity": max(0.0, min(1.0, recursion_intensity)),
        "scale_compression": max(0.0, min(1.0, scale_compression)),
        "portal_organicity": max(0.0, min(1.0, portal_organicity)),
        "mutation_magnitude": max(0.0, min(1.0, mutation_magnitude)),
        "termination_revelation": max(0.0, min(1.0, termination_revelation)),
    }
    strength = max(0.0, min(1.0, strength))

    return _generate_droste_attractor_prompt(state, mode=mode, strength=strength)


@mcp.tool()
def get_droste_domain_registry_config() -> dict:
    """Return Tier 4D integration configuration for cross-domain composition.

    Provides the domain registry entry needed to include Droste effects
    in multi-domain emergent attractor discovery. Contains domain ID,
    parameter names, available periods, and canonical state coordinates.
    """
    return {
        "domain_id": "droste",
        "display_name": "Droste Effect",
        "description": "Self-referential recursive image composition with portal geometry and content mutation",
        "mcp_server": "droste_effect_mcp",
        "parameter_names": DROSTE_PARAMETER_NAMES,
        "available_periods": sorted(set(
            p["steps_per_cycle"] for p in DROSTE_RHYTHMIC_PRESETS.values()
        )),
        "canonical_states": {name: coords for name, coords in CANONICAL_STATES.items()},
        "preset_count": len(DROSTE_RHYTHMIC_PRESETS),
        "visual_type_count": len(DROSTE_VISUAL_TYPES),
        "phase_2_6": True,
        "phase_2_7": True,
    }


@mcp.tool()
def get_server_info() -> dict:
    """Get comprehensive server metadata, capabilities, and phase status.

    Returns server identification, layer architecture summary, taxonomy
    counts, Phase 2.6 rhythmic composition status, Phase 2.7 attractor
    visualization status, and integration configuration.
    """
    return {
        "server": "droste_effect_mcp",
        "version": "2.7.0",
        "author": "Dal Marsters / Lushy Project",
        "description": "Droste effect visual vocabulary with rhythmic composition and attractor visualization",
        "architecture": {
            "layer_1": "Deterministic taxonomy lookup (7 axes, 50+ enum values)",
            "layer_2": "Compositional mapping via olog morphisms (portal specs, mutation vectors, termination specs)",
            "layer_3": "LLM synthesis for final prompt construction",
        },
        "taxonomy_axes": {
            "recursion_depth": len(RecursionDepth),
            "scale_ratio": len(ScaleRatio),
            "portal_geometry": len(PortalGeometry),
            "portal_placement": len(PortalPlacement),
            "content_mutation": len(ContentMutation),
            "termination": len(TerminationStrategy),
            "advertising_intent": len(AdvertisingIntent),
        },
        "phase_2_6_enhancements": {
            "rhythmic_composition": True,
            "morphospace_parameters": DROSTE_PARAMETER_NAMES,
            "canonical_states": len(CANONICAL_STATES),
            "rhythmic_presets": len(DROSTE_RHYTHMIC_PRESETS),
            "available_periods": sorted(set(
                p["steps_per_cycle"] for p in DROSTE_RHYTHMIC_PRESETS.values()
            )),
            "oscillation_patterns": ["sinusoidal", "triangular", "square"],
            "forced_orbit_closure": "guaranteed zero drift",
        },
        "phase_2_7_enhancements": {
            "attractor_visualization": True,
            "visual_types": len(DROSTE_VISUAL_TYPES),
            "prompt_modes": ["composite", "keywords"],
            "target_platforms": ["ComfyUI", "Stable Diffusion", "DALL-E", "Midjourney"],
        },
        "tier_4d_integration": {
            "domain_id": "droste",
            "composable": True,
            "registry_tool": "get_droste_domain_registry_config",
        },
    }



def create_server():
    return mcp

# Local execution
if __name__ == "__main__":
    mcp.run()
