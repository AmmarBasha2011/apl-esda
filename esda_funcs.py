"""مولّد تلقائياً — مكتبة esda لـ APL.

مكتبة esda للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية esda، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ESDA_FUNCS = {
    "يسدا_ادبسكان_ادبسكان": "esda.adbscan.ADBSCAN",
    "يسدا_ادبسكان_ادبسكان_ضبط_فيت_ريكويست": "esda.adbscan.ADBSCAN.set_fit_request",
    "يسدا_ادبسكان_ادبسكان_فيت": "esda.adbscan.ADBSCAN.fit",
    "يسدا_ادبسكان_جلب_كلوستير_باونداري": "esda.adbscan.get_cluster_boundary",
    "يسدا_ادبسكان_ريماب_لبلس": "esda.adbscan.remap_lbls",
    "يسدا_ادبسكان_ينسيمبل": "esda.adbscan.ensemble",
    "يسدا_اربط_كاونتس_اربط_كاونتس": "esda.join_counts.Join_Counts",
    "يسدا_اربط_كاونتس_اربط_كاونتس_حسب_كول": "esda.join_counts.Join_Counts.by_col",
    "يسدا_اربط_كاونتس_لوكال_اربط_كاونتس_لوكال": "esda.join_counts_local.Join_Counts_Local",
    "يسدا_اربط_كاونتس_لوكال_اربط_كاونتس_لوكال_ضبط_فيت_ريكويست": "esda.join_counts_local.Join_Counts_Local.set_fit_request",
    "يسدا_اربط_كاونتس_لوكال_اربط_كاونتس_لوكال_فيت": "esda.join_counts_local.Join_Counts_Local.fit",
    "يسدا_اربط_كاونتس_لوكال_بف_اربط_كاونتس_لوكال_BV": "esda.join_counts_local_bv.Join_Counts_Local_BV",
    "يسدا_اربط_كاونتس_لوكال_بف_اربط_كاونتس_لوكال_BV_ضبط_فيت_ريكويست": "esda.join_counts_local_bv.Join_Counts_Local_BV.set_fit_request",
    "يسدا_اربط_كاونتس_لوكال_بف_اربط_كاونتس_لوكال_BV_فيت": "esda.join_counts_local_bv.Join_Counts_Local_BV.fit",
    "يسدا_اربط_كاونتس_لوكال_مف_اربط_كاونتس_لوكال_MV": "esda.join_counts_local_mv.Join_Counts_Local_MV",
    "يسدا_اربط_كاونتس_لوكال_مف_اربط_كاونتس_لوكال_MV_ضبط_فيت_ريكويست": "esda.join_counts_local_mv.Join_Counts_Local_MV.set_fit_request",
    "يسدا_اربط_كاونتس_لوكال_مف_اربط_كاونتس_لوكال_MV_فيت": "esda.join_counts_local_mv.Join_Counts_Local_MV.fit",
    "يسدا_توبو_إلى_يليفاتيون": "esda.topo.to_elevation",
    "يسدا_توبو_برومينينك": "esda.topo.prominence",
    "يسدا_توبو_يسولاتيون": "esda.topo.isolation",
    "يسدا_جاما_جاما": "esda.gamma.Gamma",
    "يسدا_جاما_جاما_حسب_كول": "esda.gamma.Gamma.by_col",
    "يسدا_جيتيسورد_G": "esda.getisord.G",
    "يسدا_جيتيسورد_G_حسب_كول": "esda.getisord.G.by_col",
    "يسدا_جيتيسورد_G_لوكال": "esda.getisord.G_Local",
    "يسدا_جيتيسورد_G_لوكال_حسب_كول": "esda.getisord.G_Local.by_col",
    "يسدا_جيتيسورد_G_لوكال_كالك": "esda.getisord.G_Local.calc",
    "يسدا_جيري_جيري": "esda.geary.Geary",
    "يسدا_جيري_جيري_حسب_كول": "esda.geary.Geary.by_col",
    "يسدا_جيري_لوكال_جيري_لوكال": "esda.geary_local.Geary_Local",
    "يسدا_جيري_لوكال_جيري_لوكال_ضبط_فيت_ريكويست": "esda.geary_local.Geary_Local.set_fit_request",
    "يسدا_جيري_لوكال_جيري_لوكال_فيت": "esda.geary_local.Geary_Local.fit",
    "يسدا_جيري_لوكال_مف_جيري_لوكال_MV": "esda.geary_local_mv.Geary_Local_MV",
    "يسدا_جيري_لوكال_مف_جيري_لوكال_MV_ضبط_فيت_ريكويست": "esda.geary_local_mv.Geary_Local_MV.set_fit_request",
    "يسدا_جيري_لوكال_مف_جيري_لوكال_MV_فيت": "esda.geary_local_mv.Geary_Local_MV.fit",
    "يسدا_سماوب_سماوب": "esda.smaup.Smaup",
    "يسدا_سموثينج_اج_ادجوستيد_سموثير": "esda.smoothing.Age_Adjusted_Smoother",
    "يسدا_سموثينج_اج_ادجوستيد_سموثير_حسب_كول": "esda.smoothing.Age_Adjusted_Smoother.by_col",
    "يسدا_سموثينج_اسونكاو_معدل": "esda.smoothing.assuncao_rate",
    "يسدا_سموثينج_تشوينوسكي": "esda.smoothing.choynowski",
    "يسدا_سموثينج_ديريكت_اج_ستاندارديزاتيون": "esda.smoothing.direct_age_standardization",
    "يسدا_سموثينج_ديسك_سموثير": "esda.smoothing.Disk_Smoother",
    "يسدا_سموثينج_سباتيال_فيلتيرينج": "esda.smoothing.Spatial_Filtering",
    "يسدا_سموثينج_سباتيال_فيلتيرينج_حسب_كول": "esda.smoothing.Spatial_Filtering.by_col",
    "يسدا_سموثينج_سباتيال_معدل": "esda.smoothing.Spatial_Rate",
    "يسدا_سموثينج_سباتيال_وسيط_معدل": "esda.smoothing.Spatial_Median_Rate",
    "يسدا_سموثينج_سباتيال_يمبيريكال_بيس": "esda.smoothing.Spatial_Empirical_Bayes",
    "يسدا_سموثينج_ستاندارديزيد_مورتاليتي_راتيو": "esda.smoothing.standardized_mortality_ratio",
    "يسدا_سموثينج_سطّح": "esda.smoothing.flatten",
    "يسدا_سموثينج_كرود_اج_ستاندارديزاتيون": "esda.smoothing.crude_age_standardization",
    "يسدا_سموثينج_كيرنيل_سموثير": "esda.smoothing.Kernel_Smoother",
    "يسدا_سموثينج_مجموع_حسب_ن": "esda.smoothing.sum_by_n",
    "يسدا_سموثينج_هيدبانجينج_تريبليس": "esda.smoothing.Headbanging_Triples",
    "يسدا_سموثينج_هيدبانجينج_وسيط_معدل": "esda.smoothing.Headbanging_Median_Rate",
    "يسدا_سموثينج_هيدبانجينج_وسيط_معدل_حسب_كول": "esda.smoothing.Headbanging_Median_Rate.by_col",
    "يسدا_سموثينج_ويغتيد_وسيط": "esda.smoothing.weighted_median",
    "يسدا_سموثينج_يكسيس_ريسك": "esda.smoothing.Excess_Risk",
    "يسدا_سموثينج_يمبيريكال_بيس": "esda.smoothing.Empirical_Bayes",
    "يسدا_سموثينج_ينديريكت_اج_ستاندارديزاتيون": "esda.smoothing.indirect_age_standardization",
    "يسدا_سيجنيفيكانك_كالكولات_سيجنيفيكانك": "esda.significance.calculate_significance",
    "يسدا_سيلهاويتيس_باونداري_سيلهاويت": "esda.silhouettes.boundary_silhouette",
    "يسدا_سيلهاويتيس_سيلهاويت_اليست": "esda.silhouettes.silhouette_alist",
    "يسدا_سيلهاويتيس_مسار_سيلهاويت": "esda.silhouettes.path_silhouette",
    "يسدا_سيلهاويتيس_نيريست_لابيل": "esda.silhouettes.nearest_label",
    "يسدا_شاب_باونداري_امبليتود": "esda.shape.boundary_amplitude",
    "يسدا_شاب_ثانية_اريل_مومينت": "esda.shape.second_areal_moment",
    "يسدا_شاب_جلب_انجليس": "esda.shape.get_angles",
    "يسدا_شاب_دياميتير_راتيو": "esda.shape.diameter_ratio",
    "يسدا_شاب_رادي_راتيو": "esda.shape.radii_ratio",
    "يسدا_شاب_ريفليكسيف_انجل_راتيو": "esda.shape.reflexive_angle_ratio",
    "يسدا_شاب_ريكتانجولاريتي": "esda.shape.rectangularity",
    "يسدا_شاب_سكوارينيس": "esda.shape.squareness",
    "يسدا_شاب_شاب_فهرس": "esda.shape.shape_index",
    "يسدا_شاب_طول_ويدث_ديف": "esda.shape.length_width_diff",
    "يسدا_شاب_فراكتال_ديمينسيون": "esda.shape.fractal_dimension",
    "يسدا_شاب_فورم_عامل": "esda.shape.form_factor",
    "يسدا_شاب_كونفيكس_هول_راتيو": "esda.shape.convex_hull_ratio",
    "يسدا_شاب_مو_راتيو": "esda.shape.moa_ratio",
    "يسدا_شاب_مومينت_من_ينيرتيا": "esda.shape.moment_of_inertia",
    "يسدا_شاب_مومينت_من_ينيرتيا_جلوبال": "esda.shape.moment_of_inertia_global",
    "يسدا_شاب_مومينت_من_ينيرتيا_ريجيونس": "esda.shape.moment_of_inertia_regions",
    "يسدا_شاب_مينيموم_باوندينج_سيركل_راتيو": "esda.shape.minimum_bounding_circle_ratio",
    "يسدا_شاب_نمي": "esda.shape.nmi",
    "يسدا_شاب_يسوبيريميتريك_كوتينت": "esda.shape.isoperimetric_quotient",
    "يسدا_شاب_يسوريل_كوتينت": "esda.shape.isoareal_quotient",
    "يسدا_شاب_يكويفالينت_ريكتانجولار_فهرس": "esda.shape.equivalent_rectangular_index",
    "يسدا_طبّق_كومباريسون_اريل_ينتروبي": "esda.map_comparison.areal_entropy",
    "يسدا_طبّق_كومباريسون_كومبليتينيس": "esda.map_comparison.completeness",
    "يسدا_طبّق_كومباريسون_هوموجينيتي": "esda.map_comparison.homogeneity",
    "يسدا_طبّق_كومباريسون_وفيرلي_ينتروبي": "esda.map_comparison.overlay_entropy",
    "يسدا_طبّق_كومباريسون_يكستيرنال_ينتروبي": "esda.map_comparison.external_entropy",
    "يسدا_كراند_باراليل_كراند": "esda.crand.parallel_crand",
    "يسدا_كراند_كراند": "esda.crand.crand",
    "يسدا_لوش_LOSH": "esda.losh.LOSH",
    "يسدا_لوش_LOSH_ضبط_فيت_ريكويست": "esda.losh.LOSH.set_fit_request",
    "يسدا_لوش_LOSH_فيت": "esda.losh.LOSH.fit",
    "يسدا_لي_سباتيال_بيرسون": "esda.lee.Spatial_Pearson",
    "يسدا_لي_سباتيال_بيرسون_ضبط_فيت_ريكويست": "esda.lee.Spatial_Pearson.set_fit_request",
    "يسدا_لي_سباتيال_بيرسون_فيت": "esda.lee.Spatial_Pearson.fit",
    "يسدا_لي_سباتيال_بيرسون_لوكال": "esda.lee.Spatial_Pearson_Local",
    "يسدا_لي_سباتيال_بيرسون_لوكال_ضبط_فيت_ريكويست": "esda.lee.Spatial_Pearson_Local.set_fit_request",
    "يسدا_لي_سباتيال_بيرسون_لوكال_فيت": "esda.lee.Spatial_Pearson_Local.fit",
    "يسدا_موران_بلوت_موران_فاسيت": "esda.moran.plot_moran_facet",
    "يسدا_موران_لوكال_مف_موران_لوكال_بارتيال": "esda.moran_local_mv.MoranLocalPartial",
    "يسدا_موران_لوكال_مف_موران_لوكال_بارتيال_فيت": "esda.moran_local_mv.MoranLocalPartial.fit",
    "يسدا_موران_لوكال_مف_موران_لوكال_كونديتيونال": "esda.moran_local_mv.MoranLocalConditional",
    "يسدا_موران_لوكال_مف_موران_لوكال_كونديتيونال_فيت": "esda.moran_local_mv.MoranLocalConditional.fit",
    "يسدا_موران_موران": "esda.moran.Moran",
    "يسدا_موران_موران_BV": "esda.moran.Moran_BV",
    "يسدا_موران_موران_BV_بلوت_سكاتير": "esda.moran.Moran_BV.plot_scatter",
    "يسدا_موران_موران_BV_بلوت_سيمولاتيون": "esda.moran.Moran_BV.plot_simulation",
    "يسدا_موران_موران_BV_حسب_كول": "esda.moran.Moran_BV.by_col",
    "يسدا_موران_موران_BV_ماتريكس": "esda.moran.Moran_BV_matrix",
    "يسدا_موران_موران_بلوت_سكاتير": "esda.moran.Moran.plot_scatter",
    "يسدا_موران_موران_بلوت_سيمولاتيون": "esda.moran.Moran.plot_simulation",
    "يسدا_موران_موران_حسب_كول": "esda.moran.Moran.by_col",
    "يسدا_موران_موران_لوكال": "esda.moran.Moran_Local",
    "يسدا_موران_موران_لوكال_BV": "esda.moran.Moran_Local_BV",
    "يسدا_موران_موران_لوكال_BV_بلوت": "esda.moran.Moran_Local_BV.plot",
    "يسدا_موران_موران_لوكال_BV_بلوت_سكاتير": "esda.moran.Moran_Local_BV.plot_scatter",
    "يسدا_موران_موران_لوكال_BV_بلوت_كومبيناتيون": "esda.moran.Moran_Local_BV.plot_combination",
    "يسدا_موران_موران_لوكال_BV_جلب_كلوستير_لابيلس": "esda.moran.Moran_Local_BV.get_cluster_labels",
    "يسدا_موران_موران_لوكال_BV_حسب_كول": "esda.moran.Moran_Local_BV.by_col",
    "يسدا_موران_موران_لوكال_BV_يكسبلور": "esda.moran.Moran_Local_BV.explore",
    "يسدا_موران_موران_لوكال_بلوت": "esda.moran.Moran_Local.plot",
    "يسدا_موران_موران_لوكال_بلوت_سكاتير": "esda.moran.Moran_Local.plot_scatter",
    "يسدا_موران_موران_لوكال_بلوت_كومبيناتيون": "esda.moran.Moran_Local.plot_combination",
    "يسدا_موران_موران_لوكال_جلب_كلوستير_لابيلس": "esda.moran.Moran_Local.get_cluster_labels",
    "يسدا_موران_موران_لوكال_حسب_كول": "esda.moran.Moran_Local.by_col",
    "يسدا_موران_موران_لوكال_معدل": "esda.moran.Moran_Local_Rate",
    "يسدا_موران_موران_لوكال_معدل_حسب_كول": "esda.moran.Moran_Local_Rate.by_col",
    "يسدا_موران_موران_لوكال_يكسبلور": "esda.moran.Moran_Local.explore",
    "يسدا_موران_موران_معدل": "esda.moran.Moran_Rate",
    "يسدا_موران_موران_معدل_حسب_كول": "esda.moran.Moran_Rate.by_col",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير": "esda.mixture_smoothing.NP_Mixture_Smoother",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_أدنى_جرادينت": "esda.mixture_smoothing.NP_Mixture_Smoother.getMinGradient",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_أقصى_جرادينت": "esda.mixture_smoothing.NP_Mixture_Smoother.getMaxGradient",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_جرادينت": "esda.mixture_smoothing.NP_Mixture_Smoother.getGradient",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_ستيبسيز": "esda.mixture_smoothing.NP_Mixture_Smoother.getStepsize",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_سيد": "esda.mixture_smoothing.NP_Mixture_Smoother.getSeed",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_ليكيليهود": "esda.mixture_smoothing.NP_Mixture_Smoother.getLikelihood",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_معدل_يستيماتيس": "esda.mixture_smoothing.NP_Mixture_Smoother.getRateEstimates",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_جلب_ميكسيد_بروب": "esda.mixture_smoothing.NP_Mixture_Smoother.getMixedProb",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_حدّث": "esda.mixture_smoothing.NP_Mixture_Smoother.update",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_فيم": "esda.mixture_smoothing.NP_Mixture_Smoother.vem",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_كومبين": "esda.mixture_smoothing.NP_Mixture_Smoother.combine",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_ميكسالج": "esda.mixture_smoothing.NP_Mixture_Smoother.mixalg",
    "يسدا_ميكستور_سموثينج_NP_ميكستور_سموثير_يم": "esda.mixture_smoothing.NP_Mixture_Smoother.em",
    "يسدا_وتيل_فدر": "esda.util.fdr",
}

ESDA_CONSTS = {
    "يسدا_اربط_كاونتس_تباديل": "esda.join_counts.PERMUTATIONS",
    "يسدا_اربط_كاونتس_لوكال_بف_تباديل": "esda.join_counts_local_bv.PERMUTATIONS",
    "يسدا_اربط_كاونتس_لوكال_تباديل": "esda.join_counts_local.PERMUTATIONS",
    "يسدا_اربط_كاونتس_لوكال_مف_تباديل": "esda.join_counts_local_mv.PERMUTATIONS",
    "يسدا_توبو_HAS_TQDM": "esda.topo.HAS_TQDM",
    "يسدا_جاما_تباديل": "esda.gamma.PERMUTATIONS",
    "يسدا_جيتيسورد_تباديل": "esda.getisord.PERMUTATIONS",
    "يسدا_جيري_لوكال_مف_SKL_GE_16": "esda.geary_local_mv.SKL_GE_16",
    "يسدا_سيلهاويتيس_HAS_ريكويريمينتس": "esda.silhouettes.HAS_REQUIREMENTS",
    "يسدا_موران_تباديل": "esda.moran.PERMUTATIONS",
}

IMPORT_MODULES = ['esda', 'esda.adbscan', 'esda.correlogram', 'esda.crand', 'esda.gamma', 'esda.geary', 'esda.geary_local', 'esda.geary_local_mv', 'esda.getisord', 'esda.join_counts', 'esda.join_counts_local', 'esda.join_counts_local_bv', 'esda.join_counts_local_mv', 'esda.lee', 'esda.losh', 'esda.map_comparison', 'esda.mixture_smoothing', 'esda.moran', 'esda.moran_local_mv', 'esda.shape', 'esda.significance', 'esda.silhouettes', 'esda.smaup', 'esda.smoothing', 'esda.topo', 'esda.util']
IMPORT_CHECK = r"(?<![\w.])(?:esda)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ESDA_HELP = [
    "# esda - مكتبة esda للغة APL",
]

_ESDA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _esda_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ESDA_CONSTS:
        return ESDA_CONSTS[word]
    if word in ESDA_FUNCS:
        return ESDA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ESDA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ESDA_TOKEN.sub(_esda_replace, text)
