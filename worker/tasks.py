from worker.celery_app import celery_app
from engine.rag_processor import RAGProcessor


@celery_app.task(bind=True, max_retries=3)
def process_repository_task(self, clone_url: str, pr_number: int):
    try:
        processor = RAGProcessor(clone_url)
        processor.clone_repo()

        context_graph = processor.build_ast_graph()
        patches = processor.generate_refactoring_patches(context_graph)

        processor.create_commit_and_push(patches, pr_number)

        return {"status": "success", "pr": pr_number}

    except Exception as exc:
        self.retry(exc=exc, countdown=60)