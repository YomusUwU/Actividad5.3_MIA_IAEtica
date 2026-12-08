import analisis_ue as a


def test_sensibilidad_tiene_once_filas():
    filas, _ = a.sensibilidad_p2("/tmp/_res_test")
    assert len(filas) == 11


def test_utilidad_minima_en_rango():
    filas, _ = a.sensibilidad_p2("/tmp/_res_test")
    assert all(0 <= f["utilidad_minima"] <= 1 for f in filas)
