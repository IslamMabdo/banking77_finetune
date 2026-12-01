
# autopep8: off
import os
os.environ["KERAS_BACKEND"] = "torch"

import keras
import keras_hub

from .config import NUM_CLASSES, SEQ_LENGTH, ACTIVATION, DROPOUT, MODEL_PRESET, BATCH_SIZE

# autopep8: on


preprocessor = keras_hub.models.DistilBertTextClassifierPreprocessor.from_preset(
    MODEL_PRESET,
    sequence_length=SEQ_LENGTH,
)


model = keras_hub.models.DistilBertTextClassifier.from_preset(
    num_classes=NUM_CLASSES,
    activation=ACTIVATION,
    preprocessor=preprocessor,
    dropout=DROPOUT
)


model.compile(
    optimizer=keras.optimizers.AdamW(learning_rate=5e-5),
    loss=keras.losses.SparseCategoricalCrossentropy(from_logits=True),
    metrics=[keras.metrics.SparseCategoricalAccuracy(name="accuracy")],
)


model.fit(
    x=x_train,
    y=y_train,
    batch_size=BATCH_SIZE,
)
