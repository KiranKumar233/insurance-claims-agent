from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from rest_framework import status

from .pdf_utils import extract_text_from_pdf
from .extractor import extract_fields
from .routing import validate_fields, route_claim
from .models import Claim


class ProcessClaimView(APIView):
    """
    API endpoint to process FNOL PDF,
    extract fields, validate data, and route claim
    """

    parser_classes = [MultiPartParser]  # REQUIRED for file upload

    def post(self, request):
        # 1. Get uploaded file
        file = request.FILES.get("file")

        if not file:
            return Response(
                {"error": "No file uploaded"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            # 2. Extract text from PDF
            text = extract_text_from_pdf(file)

            

            # 3. Extract structured fields
            extracted_fields = extract_fields(text)

            # 4. Validate mandatory fields
            missing_fields = validate_fields(extracted_fields)

            # 5. Apply routing rules
            recommended_route, reasoning = route_claim(
                extracted_fields, missing_fields
            )

            print("----- EXTRACTED FIELDS -----")
            for k, v in extracted_fields.items():
                  print(k, "=>", v)
            print("----------------------------")


            # 6. Save claim to database
            Claim.objects.create(
                policy_number=extracted_fields.get("policy_number"),
                insured_name=extracted_fields.get("insured_name"),
                date_of_loss=extracted_fields.get("date_of_loss"),
                location=extracted_fields.get("location"),
                description=extracted_fields.get("description"),
                claim_type=extracted_fields.get("claim_type"),
                estimated_damage=extracted_fields.get("estimated_damage"),
                route=recommended_route,
                reasoning=reasoning
            )

            # 7. Return response (Assessment format)
            return Response(
                {
                    "extractedFields": extracted_fields,
                    "missingFields": missing_fields,
                    "recommendedRoute": recommended_route,
                    "reasoning": reasoning,
                },
                status=status.HTTP_200_OK
            )

        except Exception as e:
            # Catch unexpected errors
            return Response(
                {
                    "error": "Failed to process claim",
                    "details": str(e)
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
