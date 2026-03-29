import torch
from torch import Tensor
from transformers import Siglip2Model, Siglip2Tokenizer
from transformers.modeling_outputs import BaseModelOutputWithPooling as Output


class VectorizerService:
    def __init__(self, model_id: str = "google/siglip2-base-patch16-naflex") -> None:
        self.model = Siglip2Model.from_pretrained(model_id)
        self.tokenizer = Siglip2Tokenizer.from_pretrained(model_id)
        self.model.eval()

    @torch.no_grad()
    def get_vector(self, text: str) -> list[float]:
        def mod_tensor(tensor: Tensor) -> Tensor:
            return tensor / tensor.norm(p=2, dim=-1, keepdim=True)

        def get_vector(tensor: Tensor) -> list[float]:
            return tensor[0].cpu().tolist()

        inputs = self.tokenizer(
            [text],
            padding="max_length",
            truncation=True,
            max_length=64,
            return_tensors="pt",
        )
        outputs = self.model.get_text_features(**inputs)
        tensor = outputs.pooler_output if isinstance(outputs, Output) else None
        return get_vector(mod_tensor(tensor)) if isinstance(tensor, Tensor) else []


if __name__ == "__main__":
    vector = VectorizerService()
    result = vector.get_vector("测试")
    print(f"生成向量维度: {len(result)}")
    print(f"向量预览: {result[:5]}")
