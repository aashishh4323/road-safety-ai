from app.pipeline.processor import ProcessingPipeline


def test_pipeline_mock_mode_runs():
    pipeline = ProcessingPipeline(mock_mode=True)
    result = pipeline.process_frame(frame={"mock": True}, source_id="mock")
    assert result["mock_mode"] is True
    assert isinstance(result["detections"], list)
