from text_to_sql.semantic_layer import format_semantic_layer, load_semantic_layer


def test_default_semantic_layer_has_business_metric_definitions():
    layer = load_semantic_layer()
    text = format_semantic_layer(layer)
    assert "revenue" in layer["metrics"]
    assert "quantity" in text
    assert "delivered" in text
