
from rest_framework import serializers
from .models import Post, Comment, Tag


class CommentSerializer(serializers.ModelSerializer):
    post = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Comment
        fields = "__all__"


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"


class PostSerializer(serializers.ModelSerializer):
    comments = CommentSerializer(many=True, required=False)

    tags = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        required=False
    )
    secret_note = serializers.CharField(
    write_only=True,
    required=False
    )
    comment_count = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            "id",
            "title",
            "content",
            "created_at",
            "comments",
            "tags",
            "comment_count",
            "secret_note",
        ]

    def create(self, validated_data):
        comments_data = validated_data.pop("comments", [])
        tags_data = validated_data.pop("tags", [])

        post = Post.objects.create(**validated_data)

        post.tags.set(tags_data)

        for comment_data in comments_data:
            Comment.objects.create(
                post=post,
                **comment_data
            )

        return post

    def get_comment_count(self, obj):
        return obj.comments.count()

    def update(self, instance, validated_data):
        tags_data = validated_data.pop("tags", None)

        instance.title = validated_data.get("title", instance.title)
        instance.content = validated_data.get("content", instance.content)

        instance.save()

        if tags_data is not None:
            instance.tags.set(tags_data)

        return instance

    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError(
                "Title must contain at least 5 characters."
            )

        return value

    def validate_content(self, value):
        if len(value) < 20:
            raise serializers.ValidationError(
                "Content must contain at least 20 characters."
            )

        return value

    def validate(self, data):
        title = data.get(
            "title",
            getattr(self.instance, "title", None)
        )
        content = data.get(
            "content",
            getattr(self.instance, "content", None)
        )

        if title == content:
            raise serializers.ValidationError(
                "Title and content cannot be the same."
            )

        return data
