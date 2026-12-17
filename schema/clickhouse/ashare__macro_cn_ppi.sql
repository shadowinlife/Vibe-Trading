CREATE TABLE ashare.macro_cn_ppi
(
    `month` String,
    `ppi_yoy` Nullable(Float64),
    `ppi_mp_yoy` Nullable(Float64),
    `ppi_mp_qm_yoy` Nullable(Float64),
    `ppi_mp_rm_yoy` Nullable(Float64),
    `ppi_mp_p_yoy` Nullable(Float64),
    `ppi_cg_yoy` Nullable(Float64),
    `ppi_cg_f_yoy` Nullable(Float64),
    `ppi_cg_c_yoy` Nullable(Float64),
    `ppi_cg_adu_yoy` Nullable(Float64),
    `ppi_cg_dcg_yoy` Nullable(Float64),
    `ppi_mom` Nullable(Float64),
    `ppi_mp_mom` Nullable(Float64),
    `ppi_mp_qm_mom` Nullable(Float64),
    `ppi_mp_rm_mom` Nullable(Float64),
    `ppi_mp_p_mom` Nullable(Float64),
    `ppi_cg_mom` Nullable(Float64),
    `ppi_cg_f_mom` Nullable(Float64),
    `ppi_cg_c_mom` Nullable(Float64),
    `ppi_cg_adu_mom` Nullable(Float64),
    `ppi_cg_dcg_mom` Nullable(Float64),
    `ppi_accu` Nullable(Float64),
    `ppi_mp_accu` Nullable(Float64),
    `ppi_mp_qm_accu` Nullable(Float64),
    `ppi_mp_rm_accu` Nullable(Float64),
    `ppi_mp_p_accu` Nullable(Float64),
    `ppi_cg_accu` Nullable(Float64),
    `ppi_cg_f_accu` Nullable(Float64),
    `ppi_cg_c_accu` Nullable(Float64),
    `ppi_cg_adu_accu` Nullable(Float64),
    `ppi_cg_dcg_accu` Nullable(Float64)
)
ENGINE = MergeTree
ORDER BY (month)
SETTINGS index_granularity = 8192
